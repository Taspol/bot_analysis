# External Macroeconomic Factors Affecting NCB Data PSI Shifts

When analyzing the distribution shift (Population Stability Index - PSI) of customer features in National Credit Bureau (NCB) data between **2022-2024** and **2026**, external macroeconomic conditions are likely the primary drivers. 

## Deep Dive: The Shift from Bank to Consumer Finance Accounts

You noted a very significant PSI shift: **Customers are holding more consumer finance accounts (Non-Banks) but fewer commercial bank accounts.** 

This specific divergence is a classic indicator of macroeconomic stress and structural shifts in the Thai credit market. Here is the economic intuition behind this shift and the external factors causing it:

### 1. Tightening of Commercial Bank Credit Standards
During economic uncertainty or periods of high household debt, commercial banks become highly risk-averse. They tighten their underwriting standards, reject more loan applications, and reduce credit limits. Consequently, customers are unable to obtain or maintain bank-issued credit.
*   **How to Validate This:**
    *   Download the **Credit Conditions Report** from the [Thai Economy Publications](https://www.bot.or.th/en/thai-economy/econ-publication.html). This quarterly BOT survey explicitly measures whether commercial banks are "tightening" or "easing" their credit standards for consumer loans.

### 2. Migration to Non-Bank Lenders (Consumer Finance)
Because customers still require liquidity to manage the rising cost of living, they migrate to "Non-Bank" consumer finance companies (e.g., providers of personal loans, nano-finance, pico-finance, and certain credit cards). These institutions often have looser approval criteria but charge higher interest rates. 
*   **How to Validate This:**
    *   Look at the **Loans to Household (Table EC_MB_039_S2)** under [Monetary Statistics](https://www.bot.or.th/en/statistics/monetary-statistic.html). You can split this data by the *type* of financial institution to compare the growth trajectory of "Commercial Bank" household loans vs. "Non-Bank Financial Institution" loans.

### 3. Cost of Living and Inflationary Pressure
When inflation outpaces wage growth, consumers require micro-loans or cash advances just to cover daily expenses. Consumer finance accounts are often utilized for this day-to-day liquidity survival, leading to an increase in the *number* of these accounts per customer.
*   **How to Validate This:**
    *   Overlay your PSI shift timeline with the **Consumer Price Index (CPI)** from the Trade Policy and Strategy Office (found via the [Real Sector Statistics](https://www.bot.or.th/en/statistics/real-sector.html) page).

---

## Broader Macroeconomic Datasets to Explore

To build a complete picture of the environment between 2022-2024 and 2026, you should also pull the following datasets from the [Bank of Thailand (BOT) Statistics](https://www.bot.or.th/en/statistics.html) portal:

### 1. Interest Rates & Borrowing Costs
Interest rates directly impact debt service ratios (DSR). An increase in the policy rate between 2022 and 2026 makes bank loans more expensive and harder to qualify for.
*   **Where to find it:** [Economic and Financial Index and Indicators](https://www.bot.or.th/en/statistics/economic-and-financial-index-and-indicators.html) -> Financial Market (Table FM_RT_001_S2).

### 2. Economic Growth (GDP) & Income
Stagnant economic expansion dictates wage growth. If incomes are not rising, consumers rely more heavily on subprime consumer finance.
*   **Where to find it:** [Real Sector Statistics](https://www.bot.or.th/en/statistics/real-sector.html) -> Data from NESDC (Quarterly GDP and National Income).

### 3. Non-Performing Loans (NPL) Trends
Commercial banks preemptively shed risky accounts when they see systemic NPLs rising. Tracking the banking sector's NPL ratios will show exactly when the banks started rejecting the customers that eventually moved to consumer finance.
*   **Where to find it:** [Financial Institutions Statistics](https://www.bot.or.th/en/statistics/financial-institutions.html).

### 4. Labor Market & Employment
Job security is a primary driver of credit defaults and loan demand.
*   **Where to find it:** [Real Sector Statistics](https://www.bot.or.th/en/statistics/real-sector.html) -> The Labor Force Survey (NSO).

---

### Recommended Next Steps for Your Analysis:
1. **Download the Credit Conditions Report:** This is the "smoking gun" for why bank accounts are decreasing. If the report shows banks tightened standards in late 2024/2025, it perfectly explains your 2026 data.
2. **Compare Growth Rates:** Plot the macro growth rate of *Commercial Bank Consumer Loans* against *Non-Bank Consumer Loans* to show that the shift in your company's data mirrors the national systemic shift.
