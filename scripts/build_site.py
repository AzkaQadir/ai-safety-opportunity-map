"""Build the static site from data/opportunities.csv and docs/*.md.

Usage:  python scripts/build_site.py
Output: site/index.html (self-contained, works offline, deployable to GitHub Pages)
        data/opportunities.json
Standard library only.
"""
import csv, html, json, re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "opportunities.csv"
DOCS = ROOT / "docs"
SITE = ROOT / "site"
TEMPLATE = ROOT / "scripts" / "template.html"

REQUIRED = ["id", "opportunity_name", "organisation", "status", "pakistan_eligibility",
            "fit_level", "next_action", "information_source", "date_checked"]
ALLOWED = {
    "status": {"Open", "Rolling", "Closed"},
    "pakistan_eligibility": {"Open", "Unclear", "Restricted", "Not eligible"},
    "fit_level": {"Strong", "Possible", "Low"},
    "next_action": {"Apply", "Prepare", "Monitor", "Exclude"},
}


def load_rows():
    with open(DATA, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    errors, ids = [], set()
    for i, r in enumerate(rows, start=2):
        for k in REQUIRED:
            if not (r.get(k) or "").strip():
                errors.append(f"row {i}: missing {k}")
        for k, ok in ALLOWED.items():
            if r.get(k) and r[k] not in ok:
                errors.append(f"row {i}: {k}={r[k]!r} not in {sorted(ok)}")
        if r["id"] in ids:
            errors.append(f"row {i}: duplicate id {r['id']}")
        ids.add(r["id"])
        if r.get("deadline_date"):
            try:
                date.fromisoformat(r["deadline_date"])
            except ValueError:
                errors.append(f"row {i}: deadline_date must be YYYY-MM-DD")
    if errors:
        raise SystemExit("Data validation failed:\n  " + "\n  ".join(errors))
    return rows


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*", r"<em>\1</em>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" rel="noopener" target="_blank">\1</a>', t)
    return t


def md_to_html(md):
    """Small Markdown subset: headings, paragraphs, lists, tables, bold/italic/code/links."""
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            level = min(level + 1, 6)  # page h1 is the site title
            out.append(f"<h{level}>{inline(line.lstrip('#').strip())}</h{level}>")
            i += 1
        elif line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = block[0], [r for r in block[1:] if not all(set(c) <= set("-: ") for c in r)]
            out.append('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head)
                       + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table></div>")
        elif re.match(r"^(\s*[-*]|\s*\d+\.)\s", line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            items = []
            while i < len(lines) and re.match(r"^(\s*[-*]|\s*\d+\.)\s", lines[i]):
                items.append(re.sub(r"^(\s*[-*]|\s*\d+\.)\s+", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||\s*[-*]\s|\s*\d+\.\s)", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def main():
    rows = load_rows()
    last_review = max(r["date_checked"] for r in rows)
    stats = {
        "total": len(rows),
        "status": dict(Counter(r["status"] for r in rows)),
        "pakistan": dict(Counter(r["pakistan_eligibility"] for r in rows)),
        "fit": dict(Counter(r["fit_level"] for r in rows)),
    }
    docs = {name: md_to_html((DOCS / f"{name}.md").read_text(encoding="utf-8"))
            for name in ("how-to-use", "methodology", "project-summary")}

    (ROOT / "data" / "opportunities.json").write_text(
        json.dumps({"last_review": last_review, "stats": stats, "opportunities": rows}, indent=2, ensure_ascii=False),
        encoding="utf-8")

    page = TEMPLATE.read_text(encoding="utf-8")
    payload = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    page = (page.replace("{{DATA}}", payload)
                .replace("{{LAST_REVIEW}}", html.escape(last_review))
                .replace("{{GUIDE}}", docs["how-to-use"])
                .replace("{{METHODOLOGY}}", docs["methodology"])
                .replace("{{SUMMARY}}", docs["project-summary"]))
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(page, encoding="utf-8")

    print(f"Built site/index.html with {len(rows)} entries (last review {last_review})")
    for k in ("status", "pakistan", "fit"):
        print(f"  {k:9}: " + ", ".join(f"{v} {n}" for v, n in sorted(stats[k].items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    main()
