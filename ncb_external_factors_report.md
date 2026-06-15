# External Macroeconomic Factors Affecting NCB Data PSI Shifts

When analyzing the distribution shift (Population Stability Index - PSI) of customer features in National Credit Bureau (NCB) data between **2022-2024** and **2026**, external macroeconomic conditions are likely the primary drivers. The 2022-2024 period was characterized by post-pandemic recovery and rising inflation, while 2026 represents a different economic state entirely.

Based on an exploration of the [Bank of Thailand (BOT) Statistics](https://www.bot.or.th/en/statistics.html) portal, here are the key external factors and the specific datasets you should download to analyze their correlation with your NCB data shifts.

---

## 1. Interest Rates & Borrowing Costs
Interest rates directly impact debt service ratios (DSR) and the ability of customers to take on new credit or repay existing loans. An increase in the policy rate between 2022 and 2026 would cause a significant shift in credit scores and loan affordability.

*   **Relevant Datasets:**
    *   **Policy Interest Rate:** Reflects the central bank's macroeconomic stance.
    *   **Daily Interest Rate of Commercial Banks:** Shows the actual MLR, MOR, and MRR rates applied to consumer loans.
    *   **Interest Rates in Financial Market (Table FM_RT_001_S2):** Comprehensive historical interest rate data.
*   **Where to find it:** [Economic and Financial Index and Indicators](https://www.bot.or.th/en/statistics/economic-and-financial-index-and-indicators.html) -> Financial Market.

## 2. Household Debt & Credit Expansion
The total amount of debt held by Thai households limits new credit originations and impacts default probabilities. If household debt-to-GDP was significantly higher or lower in 2026 compared to 2022-2024, it would drastically alter the NCB data distribution.

*   **Relevant Datasets:**
    *   **Loans to Household (Table EC_MB_039_S2):** Shows outstanding credit balances aggregated at the national level.
    *   **Commercial Banks' Report on Deposits and Credits:** Provides localized insights into credit distribution.
*   **Where to find it:** [Monetary Statistics](https://www.bot.or.th/en/statistics/monetary-statistic.html) and [Financial Institutions Statistics](https://www.bot.or.th/en/statistics/financial-institutions.html).

## 3. Inflation & Consumer Price Index (CPI)
High inflation reduces real disposable income, meaning consumers have less money to service debt, leading to missed payments and deteriorating NCB profiles.

*   **Relevant Datasets:**
    *   **Consumer Price Index (CPI):** Available via the Trade Policy and Strategy Office link on the BOT Real Sector page. Measures the cost of living.
*   **Where to find it:** [Real Sector Statistics](https://www.bot.or.th/en/statistics/real-sector.html) -> Data from Trade Policy and Strategy Office.

## 4. Economic Growth (GDP)
Overall economic expansion or contraction dictates employment opportunities, wage growth, and consumer confidence—all of which heavily influence credit behavior.

*   **Relevant Datasets:**
    *   **Quarterly Gross Domestic Product (QGDP):** Shows the macro health of the Thai economy.
    *   **National Income of Thailand:** Reflects household earning trends.
*   **Where to find it:** [Real Sector Statistics](https://www.bot.or.th/en/statistics/real-sector.html) -> Data from NESDC.

## 5. Non-Performing Loans (NPL) Trends
Industry-wide NPL rates act as a trailing indicator of credit health. Comparing the overall banking sector NPL rates with your internal NCB data can validate if your observed PSI shifts are isolated to your company or part of a systemic trend.

*   **Relevant Datasets:**
    *   **Financial Institutions Performance & Operations:** Contains aggregate data on income, expenses, and NPLs across the banking sector.
*   **Where to find it:** [Financial Institutions Statistics](https://www.bot.or.th/en/statistics/financial-institutions.html).

## 6. Labor Market & Employment
Changes in employment rates and labor productivity are leading indicators for consumer credit defaults and borrowing needs.

*   **Relevant Datasets:**
    *   **The Labor Force Survey:** Employment, unemployment, and labor participation rates.
    *   **Labour Index & Labour Productivity Index:** From the Office of Industrial Economics.
*   **Where to find it:** [Real Sector Statistics](https://www.bot.or.th/en/statistics/real-sector.html) -> Data from Ministry of Labour / NSO / OIE.

---

### Next Steps for Your Analysis:
1. **Download Time-Series Data:** Extract the monthly or quarterly data for the factors above spanning **Jan 2022 to Dec 2026**.
2. **Overlay with PSI:** Plot the timeline of these external indices against the timeline of your feature PSI shifts.
3. **Correlation:** Look for inflection points. For example, did a sharp rise in the *Policy Interest Rate* in 2023 precede a shift in the *Debt Burden* feature in your 2026 NCB snapshot?
