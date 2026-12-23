"""Health check for the tracker: link status, deadlines and stale entries.

Usage:  python scripts/check_links.py [--no-network]
Writes: data/health_report.md   (exit code 1 if anything needs attention)
Standard library only.
"""
import csv, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "opportunities.csv"
REPORT = ROOT / "data" / "health_report.md"
STALE_DAYS = 30
SOON_DAYS = 14
UA = "Mozilla/5.0 (compatible; opportunity-map-link-checker/1.0)"


def check(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                final = r.geturl()
                return r.status, (final if final.rstrip("/") != url.rstrip("/") else "")
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 404, 405, 429, 501):
                continue  # many sites reject HEAD; retry with GET
            return e.code, ""
        except Exception as e:  # DNS, timeout, TLS
            if method == "GET":
                return f"error: {type(e).__name__}", ""
    return "error", ""


def main():
    offline = "--no-network" in sys.argv
    today = date.today()
    rows = list(csv.DictReader(open(DATA, encoding="utf-8-sig", newline="")))
    issues, notes = [], []

    for r in rows:
        name = r["opportunity_name"]
        checked = date.fromisoformat(r["date_checked"])
        if (today - checked).days > STALE_DAYS:
            issues.append(f"**{name}**: last checked {r['date_checked']} ({(today - checked).days} days ago). Re-verify.")
        if r["deadline_date"]:
            dl = date.fromisoformat(r["deadline_date"])
            left = (dl - today).days
            if left < 0 and r["status"] != "Closed":
                issues.append(f"**{name}**: deadline {dl} has passed but status is {r['status']}. Update status or the next round.")
            elif 0 <= left <= SOON_DAYS:
                notes.append(f"**{name}**: deadline in {left} days ({dl}).")

    if not offline:
        urls = sorted({u for r in rows for u in (r["application_link"], r["information_source"]) if u.startswith("http")})
        with ThreadPoolExecutor(max_workers=8) as ex:
            results = dict(zip(urls, ex.map(check, urls)))
        for url, (status, final) in results.items():
            if status == 403:
                notes.append(f"`{url}`: HTTP 403 (site blocks automated checks). Verify by hand.")
            elif not (isinstance(status, int) and status < 400):
                issues.append(f"`{url}`: {status}")
            elif final:
                notes.append(f"`{url}` redirects to `{final}`. Consider updating the link.")

    lines = [f"# Tracker health report: {today}", "",
             f"Entries: {len(rows)} · Needs attention: {len(issues)} · Notes: {len(notes)}", "",
             "## Needs attention", *(f"- {x}" for x in issues or ["None"]), "",
             "## Notes", *(f"- {x}" for x in notes or ["None"]), ""]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
