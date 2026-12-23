# AI Safety Opportunity Map

**A verified directory of AI safety, alignment and AI governance opportunities for students and early-career researchers, checking which ones applicants based in Pakistan can actually take part in.**

🌐 **Live site:** https://azkaqadir.github.io/ai-safety-opportunity-map/
📅 **Last reviewed:** 23 December 2026 · **24 opportunities**

Entries are checked against official sources wherever accessible. Any details that could not be independently confirmed are explicitly marked for further verification.

---

## Why this exists

Information about AI safety fellowships, courses and research programmes is scattered across dozens of websites. Most listings say *what* a programme is. Few clearly answer the questions that decide whether someone outside the US, UK or EU can apply:

- Can I take part from where I live, or does "remote" only mean remote within certain countries?
- Is it paid? Are travel, accommodation and visas covered?
- Is it realistic for someone early in their career?
- When is the deadline, and is it actually open right now?

This project answers those questions for each opportunity, focusing on applicants based in **Pakistan** and other underrepresented regions, and records the official evidence behind every answer.

## What each entry tells you

| Question | Field |
|---|---|
| What is it? | Name, organisation, type, main focus |
| Who can apply? | Intended applicant, eligibility requirements |
| Can someone in Pakistan take part? | **Open** / **Unclear** / **Restricted** / **Not eligible**, with a quote from the source as evidence |
| Is it funded? | Stipend, salary, travel, accommodation, visa costs, or "Not stated" |
| When? | Deadline, status (Open / Rolling / Closed), time commitment |
| Is it a good fit? | **Strong** / **Possible** / **Low**, with a short explanation |
| What should I do? | **Apply** / **Prepare** / **Monitor** / **Exclude** |
| Can I trust it? | Link to the official source and the date it was checked |

The website lets you search and filter by status, Pakistan eligibility, fit, type, remote-only and paid-only, and shows a live countdown to each deadline.

## What's covered

Research fellowships (e.g., MATS, SPAR, PRISM, ERA, Pivotal, LASR Labs), policy fellowships (GovAI, IAPS, Talos, LawAI), free online courses (BlueDot Impact), bootcamps (ARENA, ML4Good, TARA), hackathons (Apart Research), community-building support (Pathfinder), workshops (Global Challenges Project) and grants (EA Funds Transformative AI Fund).

Closed programmes stay in the directory, marked **Closed · monitor**, so you can prepare for the next round. They are kept separate from open ones.

## Key findings

- **Accessible and paid rarely go together.** Most programmes you can join remotely from anywhere (SPAR, PRISM, AI Safety Camp) are unpaid. Most paid programmes are in person in London or Berkeley.
- **Visa coverage is often the deciding factor.** MATS, ARENA, ERA and GovAI cover or sponsor visas. Others, such as the Anthropic Fellows Program, require existing work authorisation in the US, UK or Canada.
- **"Remote" is often limited by country.** Several paid "remote" roles only allow remote work from specific countries.
- **There is no dedicated AI safety programme in Pakistan yet.** The nearest regional programme (TARA) only runs in-person sessions in its listed cities, and the closest are in India. University groups supported by the Pathfinder Fellowship could help fill this gap.
- **The landscape changes quickly.** During a single review, one major fund closed and was replaced, two sites moved domains, and one programme page showed contradictory open and closed banners.

## How entries are verified

1. Opportunities are found through organisation websites and aggregators. Aggregators are used only to find leads, never as the source for a claim.
2. Eligibility, location, funding and deadlines are confirmed on the **official programme page or application posting** wherever it is accessible, and that page is linked in each entry.
3. Missing details are marked **"Not stated"**. Claims seen only in secondary sources are marked **"Needs confirmation"**. This applies, for example, to the LawAI entry, whose official page blocked automated access.
4. Pakistan eligibility is judged from explicit country, work-authorisation and visa statements, never from the word "remote" alone.
5. Every entry records the date it was checked. An automated checker flags broken links, passed deadlines and entries older than 30 days.
6. Before the directory is shared, the deadlines and eligibility of the main open opportunities are rechecked by hand. Each review is recorded in the [maintenance log](docs/maintenance-log.md).

The full approach is in [docs/methodology.md](docs/methodology.md).

## Repository structure

```
data/
  opportunities.csv     The directory itself: one row per opportunity (source of truth)
  opportunities.json    Generated copy for other tools
  health_report.md      Latest link and deadline check
docs/
  how-to-use.md         Reading the labels, matching guide by applicant profile, eligibility traps
  methodology.md        How opportunities were found, verified and assessed
  project-summary.md    Scope, numbers and findings
  maintenance-log.md    Record of each review: checker results and manual rechecks
scripts/
  build_site.py         Validates the CSV and builds the website
  check_links.py        Checks links, deadlines and stale entries
  template.html         Website template
site/
  index.html            The generated website (self-contained, works offline)
```

## Running it locally

Requires only **Python 3**. There are no dependencies to install.

```bash
# Rebuild the website after editing data/opportunities.csv
python scripts/build_site.py

# Check links, upcoming or passed deadlines, and stale entries
python scripts/check_links.py
```

After each check, add an entry to [docs/maintenance-log.md](docs/maintenance-log.md) recording what was flagged and what changed.

Open `site/index.html` in any browser to view the directory offline.

### Adding or updating an opportunity

Edit `data/opportunities.csv` in Excel, Google Sheets or a text editor (save as CSV, UTF-8), then run `build_site.py`. The build checks that these fields use allowed values:

| Field | Allowed values |
|---|---|
| `status` | Open, Rolling, Closed |
| `pakistan_eligibility` | Open, Unclear, Restricted, Not eligible |
| `fit_level` | Strong, Possible, Low |
| `next_action` | Apply, Prepare, Monitor, Exclude |
| `deadline_date` | `YYYY-MM-DD`, or blank if rolling or not announced |

### Extending to other countries

The `pakistan_eligibility` and `pakistan_evidence` columns are a pattern that can be repeated for any country (for example, `nigeria_eligibility` and `nigeria_evidence`), with a matching filter added in `scripts/template.html`.

## Corrections

Programme details change often. If you spot an outdated deadline, a broken link or a wrong eligibility note, please [open an issue](../../issues) with a link to the official source.

## Disclaimer

This is an independent research project. It is **not** affiliated with, or endorsed by, any organisation listed, and it does not offer referrals, introductions or recruitment services. No personal data is collected. Always confirm details on the official programme page before applying.
