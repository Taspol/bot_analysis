---
title: NCB Data PSI Shift Analysis — External Macroeconomic Drivers
tags:
  - analysis
  - NCB
  - PSI
  - credit-risk
  - Thailand
  - BOT
created: 2026-06-14
period: 2022–2026
data_sources:
  - BOT Senior Loan Officer Survey (LoanSurveyData-2026-Q1.xlsx)
  - BOT Household Loans EC_MB_039_S2
python_env: ncb_analysis (conda, Python 3.13.13)
---

# NCB Data PSI Shift Analysis — External Macroeconomic Drivers

> [!abstract] Summary
> Three PSI shifts in NCB customer features are explained by a **single macroeconomic sequence** confirmed by Bank of Thailand data (2022–2026).
>
> | Feature                                     | PSI Direction  | Root Cause                                               |
> | ------------------------------------------- | :------------: | -------------------------------------------------------- |
> | # Consumer finance accounts per customer    | **↑ INCREASE** | Bank rejection → non-bank migration & account stacking   |
> | # Bank accounts per customer                | **↓ DECREASE** | Banks tightened standards + active portfolio contraction |
> | Approval ratio (account / enquiry per user) | **↑ INCREASE** | Mix shift to higher-approval non-bank channels           |

---

## Section 1 — Macroeconomic Context: Household Debt Landscape

### Figure 1 — Household Loans by Institution & Debt-to-GDP

![[fig1_household_loans.png]]

**Key observations from BOT EC_MB_039_S2:**

| Institution                 | Q1/2024 (M Baht) | Q2/2025 (M Baht) |    Change |
| --------------------------- | ---------------: | ---------------: | --------: |
| Commercial Banks            |        6,333,352 |        6,115,423 | **−3.4%** |
| Specialized FIs (SFI)       |        4,418,992 |        4,495,795 |     +1.7% |
| Consumer Finance (Non-bank) |        1,964,043 |        1,939,836 |     −1.2% |
| **Total Household Loans**   |   **16,370,724** |   **16,308,809** | **−0.4%** |
| Household Debt / GDP        |            90.4% |            86.3% |  −4.1 ppt |

> [!info] Macro vs. Individual Customer Behaviour
> Commercial banks shed **฿217,929 million** in household credit over 5 quarters — an active portfolio reduction, not just slower growth. The household debt-to-GDP ratio fell from **90.4% → 86.3%**, signalling system-wide deleveraging.
>
> However, per-customer NCB features show individuals are **not** deleveraging. They are changing _which lender_ they hold accounts with — shifting from banks to non-bank consumer finance companies.

---

## Section 2 — Why Bank Accounts per Customer Are Decreasing

The decline in bank accounts per customer mirrors the macro balance sheet contraction, driven by two distinct mechanisms at the transaction level.

### 2.1 Credit Standards — Banks Tightened Across All Products

Diffusion Index (DI): **DI < 0 = tightening** · DI > 0 = easing · Scale: −100 to +100

### Figure 2 — Credit Standards by Loan Product

![[fig2_credit_standards.png]]

**Peak tightening by product (Q1/2024 – Q4/2024):**

| Product                         | Peak Tightening Quarter | DI Value  |
| ------------------------------- | ----------------------- | :-------: |
| Other Consumer Loans (Personal) | Q2/2024                 | **−25.8** |
| Auto Leasing                    | Q4/2023                 | **−24.2** |
| Credit Cards                    | Q4/2024                 | **−16.7** |
| Housing                         | Q1/2024                 | **−11.6** |

> [!warning] Broad-Based Risk-Off (Q2/2024)
> Banks entered a sustained tightening cycle beginning Q3/2022 (auto leasing first) that spread to all products by Q1/2024. By **Q2/2024**, every loan type registered a negative DI simultaneously — a full broad-based risk-off stance not seen since the 2009 crisis.

### 2.2 Approval Rates Went Negative — Banks Rejecting More Applications

### Figure 3 — Approval Ratio by Loan Product

![[fig3_approval_ratio.png]]

**Credit card and auto leasing approval rates collapsed:**

| Product        | Baseline Q1/2022 |    Worst Period     | Recovery Q1/2026 |
| -------------- | :--------------: | :-----------------: | :--------------: |
| Housing        |      +31.7       |   +21.7 (Q1/2023)   |    **+37.0**     |
| Credit Cards   |       +5.2       | **−13.7** (Q3/2024) |       +0.9       |
| Auto Leasing   |      −10.4       | **−38.8** (Q2/2024) |       +7.7       |
| Other Consumer |      −16.0       | **−17.4** (Q4/2024) |       −3.7       |

> [!note] Auto Leasing: Clearest Signal
> A DI of **−38.8** means far more lenders reported a _decrease_ in approval rates than an increase. For every lender approving more auto loans, roughly two were approving fewer. This directly reduces auto-financing accounts appearing in NCB data.

> [!tip] Housing is the Exception
> Housing loan approval DI stayed positive throughout. Banks continued approving mortgages — consistent with GHB government stimulus and the stronger collateral protection of mortgage-backed assets.

---

## Section 3 — Why Consumer Finance Accounts per Customer Are Increasing

### 3.1 Credit Demand Did Not Fall — Consumers Still Need Liquidity

### Figure 4 — Demand vs. Lender Willingness

![[fig4_demand_vs_willingness.png]]

**The demand-supply gap is the engine of non-bank account accumulation:**

- **Demand DI for other consumer loans** stayed positive for most of 2022–2026
  - Peaks: Q2/2022 **+40.2** · Q4/2022 **+31.5** · Q4/2023 **+29.4** · Q2/2025 **+21.6**
- **Bank credit standards DI** trended deeply negative (Q2/2024: **−25.8**)
- The two lines diverge sharply from Q1/2024 onward

This gap forces customers into a sequential application process:

1. Customer applies to bank → **rejected** (tight standards)
2. Customer applies to Consumer Finance Co. A → **approved** (looser criteria)
3. Customer applies to Consumer Finance Co. B → **approved** (still looser)
4. NCB records: **1 customer · 2+ new consumer finance accounts**

> [!info] Non-Bank Supply Stays Available
> Non-bank lenders' willingness to extend loans stayed positive across all periods (right panel of Figure 4), confirming supply-side availability from consumer finance companies while banks pulled back.

### 3.2 Product-Level Demand Breakdown

- **Credit card demand** remained consistently positive throughout
  `Q1/2022 +17.6 → Q2/2024 +19.4 → Q2/2025 +8.4`
  Consumers seek revolving credit lines even as banks tighten.

- **Other consumer loan demand** shows the strongest signal — spikes at seasonal cost-of-living and school-fee cycles:
  `Q4/2022 +31.5 · Q4/2023 +29.4 · Q2/2025 +21.6`

---

## Section 4 — Root Cause: Loan Quality Deterioration Triggered Bank Pullback

The bank tightening was not arbitrary — it was a measured response to a documented deterioration in portfolio quality.

### Figure 5 — Loan Quality Deterioration by Product

![[fig5_loan_quality.png]]

**Loan quality DI (< 0 = quality worsening) during the crisis phase:**

| Product        | Q1/2022 | Q4/2023 |  Q1/2024  |  Q2/2024  |  Q3/2024  |
| -------------- | :-----: | :-----: | :-------: | :-------: | :-------: |
| Housing        |    0    |  −13.5  | **−21.1** | **−21.2** |   −13.1   |
| Credit Cards   |  +6.3   |  −1.9   |   −2.9    | **−21.6** | **−19.4** |
| Auto Leasing   |  +8.3   |  −8.3   |   −3.2    |   +13.3   |   +14.3   |
| Other Consumer |  −3.7   |  −6.6   | **−16.6** | **−19.5** | **−18.5** |

> [!warning] Simultaneous Quality Crash (Q2/2024)
> Credit cards and other consumer loans both exceeded DI **−19** in Q2/2024 simultaneously. This aligns with household debt stress from 2023 inflation and income stagnation. Banks responded by tightening standards and slashing approval rates — making Q2/2024 and Q3/2024 the peak tightening quarters in Figures 2 and 3.

> [!note] Auto Leasing Anomaly
> Auto leasing quality _improved_ (positive DI) in Q2–Q3/2024 while approvals were still collapsing — suggesting banks tightened auto loans as a **precautionary** policy rather than reactive quality management, possibly driven by macro fear of a broader consumer default wave.

---

## Section 5 — Why Approval Ratio (Account / Enquiry per User) Is Increasing

### Figure 6 — Approval Ratio Narrative

![[fig6_approval_narrative.png]]

> [!abstract] Definition
> The **account/enquiry ratio** in NCB data = for every credit inquiry made against a customer's NCB file, how many credit accounts ultimately get opened? An increasing ratio means customers are getting approved at a higher rate relative to the number of inquiries pulled.

Three mechanisms drive the increase:

#### Mechanism 1 — Portfolio Mix Shift to High-Approval Non-Bank Channels

| Application Route                          | NCB Enquiry | Account Created | Ratio Contribution |
| ------------------------------------------ | :---------: | :-------------: | :----------------: |
| Commercial Bank (tight standards)          |      1      |  0 (rejected)   |      **0.0**       |
| Consumer Finance Company (loose standards) |      1      |  1 (approved)   |      **1.0**       |

As market share shifts to non-banks, the aggregate account/enquiry ratio rises mechanically.

**Average approval / willingness DI — Q1/2025 to Q1/2026:**

| Channel / Product                         |  Avg. DI  |
| ----------------------------------------- | :-------: |
| Housing (bank, still positive)            | **+36.9** |
| Auto Leasing Approval (non-bank recovery) | **+11.6** |
| Other Consumer Willingness (non-bank)     | **+7.1**  |
| Credit Card Approval (banks — negative)   | **−4.4**  |

#### Mechanism 2 — Auto Leasing Recovery Added Net Accounts

Auto leasing approval DI swung **−38.8 (Q2/2024) → +26.7 (Q4/2025)**, a **65-point reversal**. Customers who had NCB enquiries from declined applications in 2023–2024 now get approved in 2025. This adds accounts **without proportionally adding new enquiries**, mechanically lifting the ratio.

#### Mechanism 3 — Strategic Application Behaviour

As bank rejections became predictable, customers learn to apply directly to non-bank consumer finance companies — skipping the wasted bank enquiry entirely.

$$\text{Fewer failed enquiries} + \text{Same approvals} = \uparrow \text{Approval Ratio}$$

---

## Section 6 — Summary Dashboard

### Figure 7 — Full NCB PSI Shift Dashboard

![[fig7_summary_dashboard.png]]

---

## Section 7 — Causal Chain

```mermaid
flowchart TD
    A["🏦 Post-pandemic inflation\nReal income falls · Debt servicing harder"]
    B["📉 Loan quality deteriorates\nCredit Card DI −21.6 · Housing −21.2\nOther Consumer −19.5  ❲Q2/2024❳"]
    C["🔒 Banks tighten credit standards\nPersonal DI −25.8 · Auto −23.9 · Cards −16.7\nApproval ratios go negative"]
    D["💸 Commercial bank household loans\nfall ฿217B  −3.4%  in 5 quarters"]
    E["📊 Consumer credit demand\nstays strong\nOther loans DI +29.4  ❲Q4/2023❳"]
    F{{"Customers still\nneed credit"}}
    G["🔴 PSI SHIFT 1\nBank accounts per user ↓\nBanks rejecting more applications"]
    H["🟢 PSI SHIFT 2\nConsumer finance accounts per user ↑\nCustomers pile into non-banks\nstacking multiple accounts"]
    I["🔄 Non-bank approval rates higher\nAuto leasing rebounds 2025\nDI swings +65 pts"]
    J["🟢 PSI SHIFT 3\nApproval ratio ↑\naccount / enquiry per user\nMix shift to non-banks\nwith higher approvals"]

    A --> B
    B --> C
    C --> D
    D --> F
    E --> F
    F --> G
    F --> H
    H --> I
    I --> J

    style G fill:#FADBD8,stroke:#E74C3C,color:#000
    style H fill:#D5F5E3,stroke:#27AE60,color:#000
    style J fill:#D5F5E3,stroke:#27AE60,color:#000
    style F fill:#FEF9E7,stroke:#F39C12,color:#000
```

---

## Section 8 — Complete Data Timeline

> [!info] DI Interpretation
> **+100** = all lenders report increase / easing · **0** = no change · **−100** = all lenders report decrease / tightening
>
> Source: BOT Senior Loan Officer Survey (`LoanSurveyData-2026-Q1.xlsx`) · 46 institutions (24 banks + 22 non-banks)

### Credit Standards (Section 10) — DI < 0 means tightening

| Quarter | Housing | Credit Card | Auto Leasing | Other Consumer |
| ------- | :-----: | :---------: | :----------: | :------------: |
| Q1/2022 |  −1.0   |    +2.3     |      0       |     −13.0      |
| Q1/2023 |  −3.4   |    +5.6     |    −13.1     |     −13.6      |
| Q2/2024 |  −6.9   |    −4.3     |  **−23.9**   |   **−25.8**    |
| Q3/2024 |  −9.1   |    −7.9     |     −2.0     |   **−22.2**    |
| Q4/2024 |  −8.1   |  **−16.7**  |     −5.0     |   **−18.3**    |
| Q2/2025 |  −1.6   |    −5.6     |     −5.0     |   **−15.5**    |
| Q1/2026 |    0    |    +5.2     |      0       |      +3.3      |

### Approval Ratio (Section 9) — DI < 0 means more rejections

| Quarter | Housing | Credit Card | Auto Leasing | Other Consumer |
| ------- | :-----: | :---------: | :----------: | :------------: |
| Q1/2022 |  +31.7  |    +5.2     |    −10.4     |     −16.0      |
| Q1/2023 |  +21.7  |    +9.2     |  **−24.7**   |      −6.1      |
| Q1/2024 |  +23.4  |    +8.9     |  **−37.5**   |     −16.6      |
| Q2/2024 |  +25.0  |    +2.5     |  **−38.8**   |      −9.3      |
| Q3/2024 |  +24.6  |  **−13.7**  |  **−34.1**   |     +11.1      |
| Q4/2024 |  +25.4  |    −2.6     |     +7.9     |   **−17.4**    |
| Q1/2025 |  +21.8  |    +10.5    |    +10.0     |     −14.9      |
| Q1/2026 |  +37.0  |    +0.9     |     +7.7     |      −3.7      |

### Demand for Loans (Section 16) — DI > 0 means demand increasing

| Quarter | Housing | Credit Card | Auto Leasing | Other Consumer |
| ------- | :-----: | :---------: | :----------: | :------------: |
| Q1/2022 |  −5.3   |    +17.6    |     −1.3     |      −4.8      |
| Q2/2022 |  +11.4  |    +16.1    |     +6.4     |   **+40.2**    |
| Q4/2022 |  +7.0   |    +7.9     |    +38.3     |   **+31.5**    |
| Q4/2023 |  −7.1   |    +11.8    |     +8.8     |   **+29.4**    |
| Q1/2024 |  −10.7  |    +1.8     |  **−37.8**   |     +14.2      |
| Q2/2024 |  −7.8   |  **+19.4**  |  **−38.0**   |      +4.5      |
| Q2/2025 |  +4.9   |    +8.4     |    −13.8     |   **+21.6**    |
| Q1/2026 |  +1.9   |    −0.7     |    +21.9     |     +14.3      |

### Loan Quality (Section 18) — DI < 0 means quality worsening

| Quarter |  Housing  | Credit Card | Auto Leasing | Other Consumer |
| ------- | :-------: | :---------: | :----------: | :------------: |
| Q1/2022 |     0     |    +6.3     |     +8.3     |      −3.7      |
| Q2/2023 |   −10.8   |    −3.7     |  **−23.3**   |      −6.6      |
| Q4/2023 |   −13.5   |    −1.9     |     −8.3     |      −6.6      |
| Q1/2024 | **−21.1** |    −2.9     |     −3.2     |   **−16.6**    |
| Q2/2024 | **−21.2** |  **−21.6**  |    +13.3     |   **−19.5**    |
| Q3/2024 |   −13.1   |  **−19.4**  |    +14.3     |   **−18.5**    |
| Q2/2025 |   −2.3    |  **−11.3**  |    +17.3     |   **−15.5**    |
| Q1/2026 |     0     |    −1.9     |    +10.5     |      −0.3      |

---

## Section 9 — Recommended Validation Steps

> [!tip] Next Steps for Your Analysis

1. **Download NPL data** from BOT Financial Institutions Statistics (`DMD-FIDataT@bot.or.th`) and overlay against your NCB default-flag PSI — verify the Q2/2024 quality crash timestamp matches.

2. **Cross-reference NCB enquiry timestamps** — if enquiry counts per customer _fell_ while account counts rose or stayed flat, it confirms the strategic application shift (Mechanism 3 in [[Section 5]]).

3. **Check SFI growth separately** — SFI loans grew ฿4.42T → ฿4.50T (+1.7%) while bank loans fell. Government banks (GHB, BAAC, GSB) absorbed displaced demand and may appear as a distinct category in your NCB account-type features.

4. **Use auto leasing as a timing anchor** — the approval collapse (Q1–Q3/2024: DI −35 to −38) followed by a sharp recovery (Q4/2024 onward, peak +26.7) should produce a visible **bimodal distribution** in auto-loan PSI. Use it to anchor all other feature shift timelines.

5. **Correlation run** — download the full `LoanSurveyData-2026-Q1.xlsx` from [BOT Credit Conditions Report](https://www.bot.or.th/en/thai-economy/econ-publication/credit-conditions-report.html) and compute Spearman correlation between each DI series and your feature-level PSI values to quantify which external factor explains the most variance.

---

## Appendix — Python Environment & Reproducibility

```bash
# Reproduce all 7 figures
conda create -n ncb_analysis python=3.13 -y
conda run -n ncb_analysis pip install matplotlib numpy openpyxl pandas seaborn
conda run -n ncb_analysis python ncb_analysis.py
```

| Package    | Version |
| ---------- | ------- |
| Python     | 3.13.13 |
| matplotlib | 3.11.0  |
| numpy      | 2.4.6   |
| pandas     | 3.0.3   |
| openpyxl   | 3.1.5   |
| seaborn    | 0.13.2  |

**Data:** `LoanSurveyData-2026-Q1.xlsx` — BOT Senior Loan Officer Survey (411 KB, downloaded June 2026)  
**Script:** `ncb_analysis.py` — generates all 7 charts into `charts/`
