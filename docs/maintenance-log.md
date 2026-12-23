# Maintenance log

A record of each review of the directory. Add the newest entry at the top.

For each review: run `python scripts/check_links.py`, recheck the main open opportunities by hand on their official pages, update `data/opportunities.csv`, rebuild with `python scripts/build_site.py`, and log the results here.

---

## 23 December 2026: initial publication review

**Automated check (`check_links.py`)**
- 24 entries; all application and source links reachable.
- Needs attention: none.
- Deadlines within 14 days: BlueDot Technical AI Safety (27 Dec), BlueDot Frontier AI Governance (27 Dec), BlueDot AGI Strategy (3 Jan).
- Redirects found on the first run and fixed: `www.constellation.org/programs/astra-fellowship` → `constellation.org/programs/astra`; `www.ml4good.org` → `ml4good.org`.

**Manual recheck of main open opportunities (official pages)**

| Opportunity | What was confirmed | Result |
|---|---|---|
| MATS Summer 2027 | Stage 1 closes 10 Jan (AoE); 1 Jun – 20 Aug; travel and J-1 visa covered | No change |
| SPAR Spring 2027 | Applications open; close 13 Jan (AoE); no country or residency requirement; unpaid, with some project stipends | No change |
| PRISM 2027 | Window 15 Dec – 8 Jan; priority 30 Dec; cohort 31 Jan – 23 May; remote; no stipend mentioned | No change |
| BlueDot Technical AI Safety | Free; online; next deadlines 27 Dec, 10 Jan, 17 Jan, 14 Feb, 21 Feb | No change |
| CEA career-pivot bootcamp | Free; online; apply by 11 Jan; ideally 5+ years of experience | No change |

**Open issues**
- LawAI Summer Research Fellowship (Legal Frontiers): the official page blocks automated access (HTTP 403). Deadline and eligibility come from a search excerpt and are marked "Needs confirmation". Verify in a browser.
- PRISM weekly hours (≥20 hrs/week) come from secondary sources only and are marked "Needs confirmation".
- BlueDot AGI Strategy: "Free" was confirmed on the other BlueDot course pages but not on this course's own page.
