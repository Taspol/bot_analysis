---
title: BOT Dataset Suggestions — NCB PSI Shift Analysis
tags:
  - dataset
  - BOT
  - NCB
  - PSI
  - data-source
created: 2026-06-14
purpose: Identify and verify BOT datasets covering 2022–2024 vs. 2026 for NCB consumer finance account, bank account, and approval ratio PSI analysis
---

# BOT Dataset Suggestions — NCB PSI Shift Analysis

> [!abstract] Purpose
> This document lists all Bank of Thailand (BOT) datasets relevant to explaining three NCB feature PSI shifts, with **verified date coverage** for the comparison period **2022–2024 (baseline) vs. 2026 (current)**.
>
> **Three PSI shifts being explained:**
> - # Consumer finance accounts per customer → **↑ INCREASE**
> - # Bank accounts per customer → **↓ DECREASE**
> - Approval ratio (account / enquiry per user) → **↑ INCREASE**

---

## Coverage Verification Summary

> [!warning] Critical Gaps Found
> Three datasets have confirmed missing data for 2024 or 2026 — do not use without resolving:
> - **#3 Loan/Deposit Rate Excel** → stops June 2023, missing all 2024 & 2026
> - **#1 EC_MB_039_S2** → stops Q2/2025, no 2026 data yet
> - **#11 EC_MB_003_S2** → stops June 2025, no 2026 data

| # | Dataset | 2022 | 2023 | 2024 | 2026 | Last Data Point | Issue |
|---|---------|:---:|:---:|:---:|:---:|---|---|
| 1 | EC_MB_039_S2 — Household Loans | ✅ | ✅ | ✅ | ❌ | Q2/2025 | No 2026 data |
| 2 | Senior Loan Officer Survey | ✅ | ✅ | ✅ | ✅ | Q1/2026 | Full coverage |
| 3 | Loan Rate / Deposit Rate Excel | ✅ | ⚠️ | ❌ | ❌ | 7 Jun 2023 | Stops mid-2023 |
| 4 | Policy Rate — MPC Decision | ✅ | ✅ | ✅ | ✅ | 29 Apr 2026 | Full coverage |
| 5 | CPI | ✅ | ✅ | ✅ | ⚠️ | External (TPSO) | Verify at source |
| 6 | Quarterly GDP | ✅ | ✅ | ✅ | ⚠️ | External (NESDC) | 2026 may be preliminary |
| 7 | Labor Force Survey | ✅ | ✅ | ✅ | ⚠️ | External (NSO) | Q1–Q2/2026 likely only |
| 8 | Labour Productivity Index | ✅ | ✅ | ✅ | ⚠️ | External (OIE) | Needs direct check |
| 9 | Assets & Liabilities — FI | ✅ | ✅ | ✅ | ⚠️ | Not confirmed | JS-rendered page |
| 10 | Monetary Aggregates EC_MB_004_S2 | ✅ | ✅ | ✅ | ✅ | Apr 2026 | Full coverage |
| 11 | Depository Corps EC_MB_003_S2 | ✅ | ✅ | ✅ | ❌ | Jun 2025 | No 2026 data |
| 12 | Financial Stability Reports | ✅ | ✅ | ✅ | ⚠️ | 2025 Review | No 2026 report yet |
| 13 | Financial Market Rates FM_RT_001_S2 | ✅ | ✅ | ✅ | ✅ | Apr 2026 | Full coverage |

---

## Tier 1 — Direct Drivers ⭐⭐⭐

> [!info] These datasets directly explain account-level changes in NCB data.

---

### 1. Loans to Household by Institution Type

| Field | Detail |
|---|---|
| **Table** | `EC_MB_039_S2` |
| **Link** | https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=985&language=ENG |
| **Frequency** | Quarterly |
| **Full Range** | Q1/2012 — Q2/2025 |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ❌** | Last point Q2/2025 — no 2026 data published yet |
| **Contact** | `MonetaryStat-DMD@bot.or.th` |

**What it tells you:**
- Outstanding loan balances split by institution: Commercial Banks / Specialized FIs (SFI) / Consumer Finance (Credit Card + Leasing + Personal Loan) / Savings Cooperatives / Insurance / Pawnshops
- Household Debt-to-GDP ratio (quarterly)
- Shows the **absolute volume shift** from banks to non-banks driving the NCB feature distribution change

> [!warning] 2026 Gap
> Use **Q2/2025 as the latest available proxy** for the 2026 snapshot. The Q3/2025 and Q4/2025 data are not yet published as of June 2026.

**Key data already extracted (M Baht):**

| Quarter | Commercial Banks | SFI | Consumer Finance | Total | Debt/GDP |
|---|--:|--:|--:|--:|:---:|
| Q1/2024 | 6,333,352 | 4,418,992 | 1,964,043 | 16,370,724 | 90.4% |
| Q2/2024 | 6,278,738 | 4,423,520 | 1,972,374 | 16,359,957 | 89.4% |
| Q3/2024 | 6,228,841 | 4,454,370 | 1,958,552 | 16,357,136 | 88.5% |
| Q4/2024 | 6,209,289 | 4,497,357 | 1,965,341 | 16,425,623 | 87.9% |
| Q1/2025 | 6,141,247 | 4,496,709 | 1,939,480 | 16,313,738 | 86.7% |
| Q2/2025 | 6,115,423 | 4,495,795 | 1,939,836 | 16,308,809 | 86.3% |

---

### 2. Senior Loan Officer Survey (Credit Conditions Report)

| Field | Detail |
|---|---|
| **File** | `LoanSurveyData-2026-Q1.xlsx` |
| **Link** | https://www.bot.or.th/en/thai-economy/econ-publication/credit-conditions-report.html |
| **Frequency** | Quarterly |
| **Full Range** | Q4/2007 — Q1/2026 |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ✅** | Full coverage confirmed |
| **Respondents** | 24 banks + 22 non-banks (46 total) |

**What it tells you (Diffusion Index, DI = −100 to +100):**
- **Section 9** — Approval ratio DI per loan type (housing, credit card, auto leasing, personal)
- **Section 10** — Credit standards DI — how tight each lender type is
- **Section 11** — Willingness to extend loans DI — non-bank vs. bank supply availability
- **Section 16** — Loan demand DI — consumer demand level
- **Section 18** — Loan quality DI — root cause of bank pullback

> [!tip] Best Single Dataset
> This is the most directly relevant dataset. It separates bank from non-bank responses and covers the exact 2022 → 2026 window needed. Already downloaded and parsed — see [[ncb_psi_analysis_report]].

---

### 3. Daily Interest Rates of Commercial Banks

| Field | Detail |
|---|---|
| **Link** | https://www.bot.or.th/en/statistics/interest-rate.html |
| **Frequency** | Daily |
| **Full Range** | 4 Jan 2017 — 7 Jun 2023 (Excel) |
| **2022 ✅ / 2023 ⚠️ / 2024 ❌ / 2026 ❌** | **File stops June 2023 — critical gap** |
| **Contact** | `DMD-FIDataT@bot.or.th` |

**What it tells you:**
- **MLR** — Minimum Lending Rate (corporate/prime customers)
- **MOR** — Minimum Overdraft Rate
- **MRR** — Minimum Retail Rate — base rate for personal loans, mortgages, auto loans
- Credit card and personal loan ceiling rates

> [!warning] Critical Gap — Action Required
> The downloadable Excel files stop at **7 June 2023**. You are missing the full 2024 tightening cycle and all of 2026.
>
> **Workaround options:**
> 1. Email `DMD-FIDataT@bot.or.th` requesting the updated file for 2023–2026
> 2. Use the **Senior Loan Officer Survey "Cost of Funding" DI** (Section 12/15) as a proxy — it reflects lender-reported rate pressure through Q1/2026
> 3. Scrape daily rate from the live page at https://www.bot.or.th/en/statistics/interest-rate.html

---

### 4. Policy Interest Rate (MPC Decision History)

| Field | Detail |
|---|---|
| **Link** | https://www.bot.or.th/en/our-roles/monetary-policy/mpc-publication/policy-interest-rate.html |
| **File** | `table-mpc-2026-2-dw49y0B5.xlsx` |
| **Frequency** | Per MPC meeting (~6x per year) |
| **Full Range** | Historical — as of 29 Apr 2026 |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ✅** | Full coverage confirmed |

**What it tells you:**
- Exact dates and magnitude of every rate hike/cut
- Thailand's rate cycle: BOT hiked from **0.50% → 2.50%** during 2022–2024
- This rate cycle is the **single upstream trigger** for all downstream NCB PSI effects

**Known rate timeline (2022–2026):**

| Date | Rate | Change | Direction |
|---|:---:|:---:|---|
| 10 Aug 2022 | 0.75% | +0.25% | ↑ First hike post-pandemic |
| 28 Sep 2022 | 1.00% | +0.25% | ↑ |
| 30 Nov 2022 | 1.25% | +0.25% | ↑ |
| 1 Feb 2023 | 1.50% | +0.25% | ↑ |
| 29 Mar 2023 | 1.75% | +0.25% | ↑ |
| 31 May 2023 | 2.00% | +0.25% | ↑ |
| 2 Aug 2023 | 2.50% | +0.25% | ↑ Peak rate |
| 2024–2025 | 2.50% → 2.00% | −0.50% | ↓ Gradual easing begins |
| Apr 2026 | ~1.75% | — | ↓ Easing continues |

---

## Tier 2 — Macro Context ⭐⭐

> [!info] These datasets explain the economic environment that put consumers under stress and drove migration to non-banks.

---

### 5. Consumer Price Index (CPI)

| Field | Detail |
|---|---|
| **Source** | Trade Policy and Strategy Office (TPSO) via BOT |
| **Link** | https://www.bot.or.th/en/statistics/real-sector.html → Data from TPSO |
| **Frequency** | Monthly |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ⚠️** | Likely available — must verify at TPSO directly |
| **Direct source** | https://www.price.moc.go.th/en |

**What it tells you:**
- Headline CPI and core CPI monthly
- When CPI growth exceeded wage growth (2022–2023 peak), real purchasing power fell
- Consumers took on non-bank debt to cover daily expenses → direct driver of "Other Consumer Loans" demand DI staying positive through 2025

---

### 6. Quarterly GDP (QGDP) & National Income

| Field | Detail |
|---|---|
| **Source** | NESDC via BOT |
| **Link** | https://www.bot.or.th/en/statistics/real-sector.html → Data from NESDC |
| **Frequency** | Quarterly |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ⚠️** | 2026 likely preliminary only |
| **Direct source** | https://www.nesdc.go.th/main.php?filename=national_account |

**What it tells you:**
- GDP growth rate — Thailand grew only ~2–3% in 2023–2024
- Household disposable income trends
- When growth is weak, wage stagnation → borrowers struggle to repay → NPL rises → banks tighten further

---

### 7. Labor Force Survey

| Field | Detail |
|---|---|
| **Source** | National Statistical Office (NSO) via BOT |
| **Link** | https://www.bot.or.th/en/statistics/real-sector.html → Data from NSO |
| **Frequency** | Quarterly |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ⚠️** | Q1–Q2/2026 likely available, Q3–Q4 not yet |
| **Direct source** | https://www.nso.go.th/nsoweb/nso/survey_detail/19 |

**What it tells you:**
- Employment rate, unemployment rate, labor force participation
- Gig/informal workers are more likely to be **rejected by banks** (no payslip) but **approved by non-bank consumer finance** (lower documentation requirements)
- Explains why specific customer segments show the highest consumer finance account accumulation in NCB data

---

### 8. Labour Productivity Index

| Field | Detail |
|---|---|
| **Source** | Office of Industrial Economics (OIE) via BOT |
| **Link** | https://www.bot.or.th/en/statistics/real-sector.html → Data from OIE |
| **Frequency** | Monthly |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ⚠️** | Needs direct check at OIE |
| **Direct source** | https://www.oie.go.th/en/statistics |

**What it tells you:**
- If productivity falls, real wages fall even if nominal wages stay flat
- Directly pressures household debt servicing capacity → contributes to NPL deterioration

---

## Tier 3 — Financial System Validation ⭐

> [!info] Use these to confirm that bank-level tightening was systemic and not isolated to any single institution.

---

### 9. Summary Statement of Assets & Liabilities

| Field | Detail |
|---|---|
| **Link** | https://www.bot.or.th/en/statistics/financial-institutions/summary-statement-of-assets-and-liabilities.html |
| **Frequency** | Monthly |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ⚠️** | Coverage not confirmed — JS-rendered page |
| **Contact** | `DMD-FIDataT@bot.or.th` |

**What it tells you:**
- Balance sheet of the entire commercial banking sector
- Total loans outstanding, NPL ratios, provisions held
- Confirms that the portfolio contraction in EC_MB_039_S2 is system-wide, not an isolated bank

---

### 10. Monetary Aggregates and Components

| Field | Detail |
|---|---|
| **Table** | `EC_MB_004_S2` |
| **Link** | https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=7&language=eng |
| **Frequency** | Monthly |
| **Full Range** | JAN 1997 — APR 2026 |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ✅** | Full coverage confirmed |

**What it tells you:**
- Broad money (M2, M3) growth rate
- Total credit growth at macro level
- When credit growth slows while consumer demand stays high → the gap is structurally filled by non-banks

---

### 11. Depository Corporations Survey

| Field | Detail |
|---|---|
| **Table** | `EC_MB_003_S2` |
| **Link** | https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=5&language=eng |
| **Frequency** | Monthly |
| **Full Range** | JAN 2003 — JUN 2025 |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ❌** | Stops June 2025 — no 2026 data |

**What it tells you:**
- Claims on private sector broken down by institution type
- Direction of credit flow between depository institutions and the economy
- Cross-validates the institution-level shift seen in EC_MB_039_S2

> [!warning] 2026 Gap
> Stops at June 2025. Use EC_MB_004_S2 (full through Apr 2026) as a substitute for the 2026 data point.

---

### 12. Financial Stability Reports (PDF)

| Field | Detail |
|---|---|
| **Link** | https://www.bot.or.th/en/research-and-publications/reports/financial-stability-report.html |
| **Frequency** | Annual + mid-year review |
| **Available** | 2013–2024 annual · 2024 Review · 2025 Review |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ⚠️** | No 2026 report — 2025 Review is the latest |

**What it tells you:**
- BOT's own macro-prudential commentary on household debt trends
- NPL narrative and credit quality concerns
- The **2023 and 2024 reports** explicitly discuss why banks tightened consumer lending — use as qualitative validation for PSI findings

---

### 13. Financial Market Rates

| Field | Detail |
|---|---|
| **Table** | `FM_RT_001_S2` |
| **Link** | https://www.bot.or.th/en/statistics/economic-and-financial-index-and-indicators.html → Financial Market |
| **Frequency** | Monthly |
| **Full Range** | JAN 2005 — APR 2026 |
| **2022 ✅ / 2023 ✅ / 2024 ✅ / 2026 ✅** | Full coverage confirmed |

**What it tells you:**
- Interbank rates, bond yields, benchmark market rates
- When cost of funds rises for banks → passed on via higher lending rates → more borrowers fail DSR tests → rejected → migrate to non-banks

---

## Practical Download Strategy

> [!tip] Recommended Order — Focus on What Has Full Coverage First

```
Step 1 — Download now (full 2022–2026 coverage confirmed):
  ✅  #2  Senior Loan Officer Survey      → already downloaded
  ✅  #4  Policy Rate MPC Excel           → already downloaded
  ✅  #10 Monetary Aggregates EC_MB_004   → use date range selector for 2022–2026
  ✅  #13 Financial Market Rates FM_RT    → use date range selector for 2022–2026

Step 2 — Use with Q2/2025 as 2026 proxy:
  ⚠️  #1  EC_MB_039_S2 Household Loans   → already downloaded (stops Q2/2025)
  ⚠️  #11 EC_MB_003_S2 Depository Corps  → download, stops Jun 2025

Step 3 — Verify at external source:
  ⚠️  #5  CPI                            → check www.price.moc.go.th/en
  ⚠️  #6  GDP                            → check www.nesdc.go.th
  ⚠️  #7  Labor Force Survey             → check www.nso.go.th

Step 4 — Request from BOT directly:
  ❌  #3  Loan/Deposit Rate Excel        → email DMD-FIDataT@bot.or.th
          (existing file stops Jun 2023 — missing 2024 and 2026)
```

---

## For Interest Rate Data (2024–2026 Workaround)

Since the Loan Rate Excel stops at **June 2023**, use the Senior Loan Officer Survey's **"Factors Affecting Credit Standards → Cost of Funding" DI** (Sections 12 and 15 in the Excel) as a proxy for rate pressure — it captures how lenders experienced funding cost changes through Q1/2026 without requiring the raw rate numbers.

| Period | Cost of Funding DI (Other Consumer Loans) | Interpretation |
|---|:---:|---|
| Q1/2022 | +15.4 | Funding costs rising slightly |
| Q1/2023 | +4.2 | Costs elevated, passed on to borrowers |
| Q1/2024 | +19.2 | **Sharp funding cost increase** — peak pressure |
| Q2/2024 | +16.0 | Still elevated |
| Q2/2025 | +14.9 | Still above baseline |
| Q1/2026 | +5.4 | Easing as BOT cuts policy rate |

---

## Related Notes

- [[ncb_psi_analysis_report]] — Full analysis with visualisations using datasets #1 and #2
- [[ncb_external_factors_report]] — Initial factor identification
- [[ncb_external_factors_report_2]] — Deep dive on bank-to-non-bank migration
