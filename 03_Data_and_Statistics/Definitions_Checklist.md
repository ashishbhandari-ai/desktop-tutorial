# Definitions Checklist

Every term this project uses, in the words of the body that defines it. Nepal's labour statistics are confusing mostly because the same word means different things to different agencies — "youth", "unemployed", "informal", "migrant". Using the wrong one is the single easiest way to produce a wrong finding, so each entry below records the official definition, the citation, how this project applies it, and the trap.

**Citation format used throughout:** Organisation, *Title & Publication Year*, **Data Period**, Page/Table, Exact Definition. Where I could not read the defining clause directly, the entry says so.

---

## 1. Core labour-market terms (ILO / NSO)

### Unemployment
> Persons of working age who, during the reference period, were (a) **without work**, (b) **currently available for work**, and (c) **seeking work**.

- **Citation:** International Labour Organization, *Resolution concerning statistics of work, employment and labour underutilization* (19th ICLS), 2013, **standard in force**, paras 9–13, definition of unemployment.
- **Nepal's application:** NSO, *Nepal Living Standards Survey IV 2022/23*, 2024, **data period 2022/23**, Ch. 13 (Labour and Employment), **7-day reference period**.
- **How this project uses it:** the three-condition test. A person studying full-time and not seeking work is *not* unemployed, however much they may want a job later.
- **Trap:** unemployment is a *share of the labour force*, not of the population. 4.7% of all adults 15+ were unemployed in 2022/23; 12.6% of the labour force. Both are correct and they are different numbers.

### Employment and own-use production
> Under the 19th ICLS, **employment** covers work for pay or profit. **Own-use production of goods** — growing food mainly for one's own household — is *work*, but it is **outside the labour force** for the purpose of measuring unemployment.

- **Citation:** ILO, *19th ICLS Resolution*, 2013, **standard in force**, paras 14–22 (employment) and para 27 (own-use production).
- **Nepal's application:** NSO, *NLSS IV 2022/23*, 2024, **2022/23**, Ch. 13, Sec. 13.2 — NSO states that subsistence farming is treated this way, following the 19th ICLS.
- **How this project uses it:** this single convention explains why 62.9% of Nepali adults are "outside the labour force" without being idle. Of that group, 32.4% are employed and 4.7% unemployed (32.4 + 4.7 + 62.9 = 100%).
- **Trap:** reading 62.9% "inactive" as 62.9% "doing nothing". It contains students, unpaid carers, older people, and subsistence farmers.

### Labour force, labour-force participation rate, unemployment rate
> **Labour force** = employed + unemployed. **LFPR** = labour force ÷ population (15+). **Unemployment rate** = unemployed ÷ labour force.

- **Citation:** ILO, *19th ICLS Resolution*, 2013, **standard**, paras 8–13; NSO, *NLSS IV 2022/23*, 2024, **2022/23**, Ch. 13, Tables 13.9 and 13.13.
- **Nepal, 2022/23:** LFPR 37.1%; employed 32.4% of population 15+; unemployed 4.7% of population 15+; unemployment rate 12.6%; 4.7 ÷ 37.1 ≈ 12.6%.
- **How this project uses it:** never quoting an unemployment rate without saying what the denominator is. Youth unemployment of 22.7% sits on a youth labour force of roughly 26.5% — a figure still pending a table-level check (task P03).
- **Trap:** saying "22.7% of young people are unemployed". It is 22.7% of the youth *labour force*.

### Underemployment / labour underutilisation
> **Time-related underemployment:** persons in employment who (a) worked less than a specified threshold, (b) were willing to work additional hours, and (c) were available to do so during the reference period.

- **Citation:** ILO, *19th ICLS Resolution*, 2013, **standard**, paras 30–34; NSO, *NLSS IV 2022/23*, 2024, **2022/23**, Ch. 13 (underemployment section).
- **How this project uses it:** as the honest companion to the unemployment rate. A farmer working 80 days a year is *employed* and *underemployed* at the same time; the unemployment rate cannot see them.
- **Trap:** two different concepts share the word. **Time-related** underemployment is a statistical category with an official definition. **Skills-related** underemployment ("I am overqualified") is a research construct with no ILO statistical definition. Do not use them interchangeably.

### NEET (not in employment, education or training)
> The **NEET rate** is the share of young people who are neither employed nor in education or training, expressed as a percentage of the **total youth population** — not of the labour force.

- **Citation:** ILO, *Global Employment Trends for Youth 2020*, 2020, **data period to 2019**, statistical annex, definition of NEET.
- **Nepal:** **no consistent national NEET series exists.** Estimates in commentary cluster near one-third of young people, and ILO modelled regional figures exist, but no NLSS IV NEET table was located for this project.
- **How this project uses it:** reported as "estimates cluster around a third", flagged as a data gap (`09_Research_Audit/Mistakes_and_Corrections.md`, A15), and never used as a precise figure.
- **Trap:** NEET is a *population* share; unemployment is a *labour-force* share. A country can have high NEET and low unemployment simultaneously — Nepal does.

### Informal employment (two incompatible measures)
> **Informal sector (enterprise-based):** employment in unincorporated household enterprises in the informal sector. **Informal employment (worker-based):** all jobs — in formal or informal enterprises — that lack formal contract, social protection or legal recognition, *including agricultural self-employment*.

- **Citation (enterprise-based):** NSO, *Nepal Labour Force Survey 2017/18*, 2019, **data period 2017/18**, informal-sector chapter — **62.2%** of employment.
- **Citation (worker-based):** ILO/World Bank reporting for 2024 — **84.6%** of employment, which includes the agricultural self-employed.
- **How this project uses it:** both figures, side by side, with the definition named each time. They are different measures of different populations, **not a trend** from 62.2% to 84.6%.
- **Trap:** presenting the two as a five-year rise. That would be a fabricated finding produced entirely by a definitional change.

---

## 2. "Youth" — the definition that changes the answer

> **Statistical standard:** youth = persons aged **15–24**.
> **Nepal's policy definition:** youth = citizens aged **16–40**.

- **Citation (statistical):** United Nations/ILO standard, used by NSO — NSO, *NLSS IV 2022/23*, 2024, **2022/23**, Ch. 13 age-group tabulation (15–24, 25–44, 45–64, 65+).
- **Citation (policy):** Government of Nepal, *National Youth Policy, 2072 (2015)* and *National Youth Council Act, 2072 (2015)*, **in force 2015**, definition clause: *"Youth means citizens within the age bracket of 16 to 40 years."*
- **Reported but unverified:** commentary on the *National Youth Policy, 2082 (2025)* states that the age group **18–35** will now be treated as youth. The National Youth Council Act has reportedly **not** been amended, so the legal definition may remain 16–40. **This project does not rely on it**; the 2025 policy text should be read before anyone cites the 18–35 bracket. Flagged in `08_References/Source_Register.csv` as a gap rather than used.
- **How this project uses it:** **15–24 throughout**, because every NLSS IV figure is tabulated on that band and comparability matters more than rhetoric. The paper states the choice explicitly and notes the mismatch.
- **Trap:** saying "youth unemployment in Nepal" as if it covered all Nepali youth. Under the policy definition, a 35-year-old is youth; under the statistical definition they are not. A policy targeting "youth" to age 40 is a different policy from one targeting 15–24, and the two cannot be evaluated against the same statistics.

---

## 3. Migration — three distinct populations

### Foreign labour migration
> Departure abroad for **wage employment**, authorised by a **labour permit** issued by the Department of Foreign Employment under the Foreign Employment Act.

- **Citation:** Ministry of Labour, Employment and Social Security, *Nepal Labour Migration Report 2024*, 2025, **data period FY 2022/23 and 2023/24**, Ch. 2–3, DoFE labour-approval tables.
- **What the count is:** **permits issued**, not unique persons, and not departures. A renewal is a separate permit for someone already abroad.
- **How this project uses it:** labelled "labour approvals/permits" everywhere, never "migrants". 839,266 permits in FY 2024/25 with 39.7% renewals is not 839,266 people leaving home for the first time.
- **Excluded by construction:** migration to India (open border, no permit), undocumented movement, and dependants.

### International education migration (student migration)
> Departure abroad for **study**, recorded through a **no-objection certificate (NOC)** issued by the Ministry of Education, Science and Technology — a different instrument, a different ministry and a different legal basis from a labour permit.

- **Citation:** student departure figures are reported by destination in secondary reporting of Ministry of Education / NOC data, **data period 2025/26** (e.g. Japan 81,219; UK 36,339; Australia 34,183). Status: **verified secondary, Tier 3** — see `08_References/Source_Register.csv`.
- **How this project uses it:** reported **separately** and never added to labour permits. The paper notes that a student may convert to a work visa later, which is one reason the two flows cannot simply be summed.
- **Trap:** combining them into a single "emigration" headline. That double-counts status changes and merges two decisions — earning and studying — that have different drivers.

### Absentee population (census)
> Household members who have been **absent from the household for six months or more**, as recorded in the national census.

- **Citation:** National Statistics Office, *National Population and Housing Census 2021*, 2023, **census date 2021**, absentee/migration tables.
- **How this project uses it:** as a check on permit data, because the census *does* capture migration to India that permits miss. Roughly 2.19 million people were absent at the 2021 census, a large share of them male and aged 15–29 (56% of male absentees).
- **Trap:** treating census absentees and permit totals as the same measure. They measure different things over different windows (six months vs one permit).

---

## 4. Supplementary terms used in the analysis

| Term | Definition | Citation | Use in this project |
|---|---|---|---|
| **Working-age population** | Population aged 15 and over | NSO, *NLSS IV 2022/23*, 2024, **2022/23**, Ch. 13 | Denominator of the 32.4% employed / 37.1% LFPR figures |
| **Remittances** | Current transfers from workers abroad to households at home | Nepal Rastra Bank, *Current Macroeconomic and Financial Situation 2024/25*, 2025, **FY 2024/25** | Rs 1,723.27bn, 28.2% of GDP |
| **Remittances as % of GDP** | Gross workers' remittances ÷ nominal GDP | NRB, *Annual Report FY 2024/25*, 2026, **FY 2024/25** | 28.2% (from 25.3%). A 35.8% figure circulates and is unresolved — audit A06 |
| **Dutch disease** | Currency inflows from a boom sector raise the real exchange rate and draw resources out of tradables | World Bank, *Nepal Country Economic Memorandum*, 2025, **1996–2023**, growth chapter | Mechanism discussed, **not estimated** — limitations L11 |
| **Male/female LFPR gap** | Male LFPR minus female LFPR, in percentage points | NSO, *NLSS IV 2022/23*, 2024, **2022/23**, Table 13.9 | 28.3 points nationally; 38.4 in Madhesh |
| **Cash-for-work** | Public works paying a wage for labour, as distinct from job matching | ILO & MoLESS, *Assessment of Public Employment Services and Labour Market Policies in Nepal*, 2025, **fieldwork Dec 2024–Jan 2025** | The PMEP model this project criticises |

---

## 5. Terms this project refuses to use, and why

| Don't write | Write instead | Why |
|---|---|---|
| "22.7% of youth are unemployed" | "22.7% of the **youth labour force**" | The denominator is the labour force, not the population |
| "youth" without an age band | "youth (15–24)" or "youth (16–40, policy definition)" | The two definitions differ by 16 years |
| "informal sector" as a synonym for informal employment | "informal sector (62.2%, enterprise-based)" / "informal employment (84.6%, worker-based)" | Different populations; the swap manufactures a fake trend |
| "1.51 million migrants" | "1.51 million **permits** over two fiscal years, 37% of them renewals" | Permits are not people |
| "emigration" using permits and student NOCs together | "labour permits" and "student departures", reported separately | Two systems, two decisions, one possible double count |
| "migration is caused by unemployment" | "migration is associated with…" + the named mechanism | No dataset links pre-migration employment status to the decision |
| "the unemployed" for people outside the labour force | "outside the labour force" | Students and carers are not unemployed |

---

## 6. Reading status

| Definition | Read in the defining document? | Status |
|---|---|---|
| Unemployment, employment, own-use production (19th ICLS) | Yes — resolution text | Verified |
| Labour force / LFPR / unemployment rate arithmetic | Yes — NSO Ch. 13 | Verified |
| Time-related underemployment | Partly — NSO chapter read, exact threshold not extracted | **Pending** |
| NEET | No Nepali series located | **Gap, flagged (A15)** |
| Informal sector 62.2% | Yes — NLFS 2017/18 | Verified |
| Informal employment 84.6% | Reporting only | Verified secondary |
| Youth 16–40 (policy) | Secondary reporting of the Policy and Act | Verified secondary — policy text not read |
| Youth 18–35 (2025 policy) | Commentary only | **Unverified — not used** |
| Labour permit meaning | Yes — MoLESS report and DoFE description | Verified |
| Student NOC meaning | Reporting only | Verified secondary |
| Census absentee definition | Secondary reporting | **Pending** |
