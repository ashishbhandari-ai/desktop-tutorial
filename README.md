# Youth Unemployment and Foreign Migration in Nepal

A secondary-research economics project for Grade 11, by **Ashish Bhandari**.

**Research question.** What is the relationship between youth unemployment and foreign labour migration in Nepal, and what does the structure of that relationship suggest about its causes?

**Short answer.** They are related, but not in the way the question usually assumes. Youth unemployment is high (22.7 per cent) on a small labour force (about 26.5 per cent participation). Unemployment *falls* as education and income rise. Migration is driven less by joblessness than by the gap between what work pays here and what it pays abroad, by networks that lower the cost of leaving, and by a labour market that creates too few jobs for anyone — employed or not. Roughly 800,000 labour permits a year, and remittances at 28.2 per cent of GDP, are the visible result.

---

## Start here

| If you want | Read |
|---|---|
| The finished argument | `05_Research_Paper/Complete_Research_Paper.md` |
| The numbers and where they come from | `03_Data_and_Statistics/Verified_Statistics.csv` + `Data_Dictionary.md` |
| How the study was done, and what it cannot do | `04_Methodology/Research_Methodology.md` + `09_Research_Audit/Research_Limitations.md` |
| What went wrong and what was corrected | `09_Research_Audit/Mistakes_and_Corrections.md` |
| The slides | `07_Presentation/Presentation_Outline.md` (deck is in Google Slides) |
| Definitions of every term, with official sources | `03_Data_and_Statistics/Definitions_Checklist.md` |
| What each hypothesis predicted and what happened to it | `06_Analysis/Hypothesis_Evidence_Map.md` |
| The reading trail, week by week | `10_Research_Journal/Evidence_Log.md` |
| What is still unfinished | `COMPLETION_REPORT.md` |
| Text to reuse in an application | `APPLICATION_BLURB.md` |

---

## Layout

```
00_Source_Documents_As_Received/   the original uploads, unedited
01_Research_Proposal/              proposal and objectives (O1–O9)
02_Literature_Review/              review by theme; source-by-source analysis
03_Data_and_Statistics/            statistics register, data dictionary, definitions, 8 charts
04_Methodology/                    method, questionnaire, interview guide, templates, analysis plan
05_Research_Paper/                 the paper, 23 sections
06_Analysis/                       findings (F1–F10), hypothesis map, critical analysis, recommendations
07_Presentation/                   speaker outline for the 18-slide deck
08_References/                     APA 7th reference list, source register
09_Research_Audit/                 limitations, mistakes and corrections, QC report
10_Research_Journal/               progress log, evidence log, decision log
11_Launch_Pack/                    publishable article, launch posts, teacher email, R1 one-pager
big-website/                       interactive data-story site (“2,300 a day”)
```

Files are the canonical copy. Datasets and documents live here in GitHub; the deck lives in Google Slides; project status is tracked in Notion.

---

## Ten-week progress

| Week | Stage | State |
|---|---|---|
| 1 | Read the school brief and the original notebook; set the question; copy source documents verbatim | Done |
| 2 | NLSS IV labour chapter: age, sex, province, education, quintile; definitions checklist | Done — four figures still pending a table check |
| 3 | Migration data: permits, destinations, renewals, provinces; the provincial puzzle identified | Done — the causal question withdrawn this week |
| 4 | Policy: PMEP outcomes, Employment Service Centres, Right to Employment Act, wage comparisons | Done |
| 5 | Macro context: remittances, growth, firm structure; evidence log closed | Done — remittance/GDP conflict logged, not resolved |
| 6 | Statistics register built (78 rows); source register (20 sources) | Done |
| 7 | Charts written as code so every figure regenerates from the CSV | Done — 8 figures |
| 8 | Paper drafted, 23 sections; proofread against the register | Done |
| 9 | Audit: 16 corrections, 19 limitations, QC report, decision log | Done |
| 10 | Deck (18 slides), Notion dashboard, README and completion report | Done — deck layout still to be checked in a browser |

Milestones still open: verifying four figures in NLSS IV Tables 13.8/13.13 (P01–P03), and teacher approval for the exploratory survey (P07). Neither blocks the findings.

## The three findings that matter

**1. The education story is the opposite of the expected one.** Unemployment is 18.1 per cent for people with basic schooling and 6.3 per cent for bachelor's degree holders. The graduate problem is not unemployment — 28 per cent of tertiary-educated young people are outside the labour force entirely. *(This is one of four figures still pending verification against the NLSS IV tables; see `Research_Limitations.md` L7.)*

**2. Migration is not mainly an unemployment response.** The province with the weakest labour-market outcomes (Sudurpashchim) sends among the fewest migrants, while provinces with better outcomes send more. Leaving requires capital, a network and a contact — the people who can afford to leave are not usually the ones with no work at all.

**3. The state's employment machinery does not match jobs to people.** 63 per cent of Employment Service Centres register no vacancies. The Prime Minister's Employment Programme registered 797,725 people and put 55,151 into work — 6.9 per cent — for an average of 71.78 days.

---

## What is not here

- **No primary data.** The survey of 20–30 young adults and the teacher interviews are designed, documented, and explicitly **not conducted**. They await teacher approval.
- **No causal claim.** No Nepali dataset links a person's employment status before migration to the decision to migrate. The paper says so, and says what would be needed to fix it.
- **No claim of review or publication.** Nothing here has been submitted, published or approved by any institution.

---

## 🌐 Interactive website — “2,300 a day”

The whole argument as a publish-ready data-story site (all 8 charts, a live
permits counter, a wage-gap calculator, filterable recommendations, and the
honest audit): **`big-website/index.html`** — serve the repo root and open
`/big-website/`, or publish `big-website/` via GitHub Pages (see
`big-website/README.md`). Sharing copy — a WordPress-ready article, launch
posts, a teacher email and the one-page R1 proposal to DoFE — is in
**`11_Launch_Pack/`**.

---

## Reproducing the charts

```bash
pip install matplotlib --break-system-packages
cd 03_Data_and_Statistics && python3 make_charts.py
```

Reads `Verified_Statistics.csv`, writes `Charts/fig1`–`fig6` at 200 dpi.

---

## A note on how this was made

Secondary research, statistical analysis and drafting were done with AI assistance, used as a research assistant and an editor. Every statistic was checked against its source and logged in the register with a verification status; four did not survive full verification and are flagged. The reasoning, the correction of the original hypothesis and the decision to declare the causal question unanswerable are the author's. `09_Research_Audit/` exists so a reader can judge the work on its evidence rather than on how it was produced.
