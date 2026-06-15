"""
Dataset Explorer — BOT Data for NCB PSI Analysis
Reads all three files in dataset/ and reports:
  - Structure, shape, available date ranges
  - Key values for 2022–2024 vs 2026 comparison
  - Summary of what each dataset can and cannot tell us

Python 3.13 | conda env: ncb_analysis
Run: ~/miniconda3/envs/ncb_analysis/bin/python3 explore_datasets.py
"""

import openpyxl
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime

DATASET_DIR = Path("/Users/Taspol/Documents/bot_data_analysis/dataset")
SEP = "=" * 70

# ─────────────────────────────────────────────────────────────────────────────
# Helper
# ─────────────────────────────────────────────────────────────────────────────
def section(title: str):
    print(f"\n{SEP}")
    print(f"  {title}")
    print(SEP)


def subsection(title: str):
    print(f"\n{'─' * 50}")
    print(f"  {title}")
    print("─" * 50)


# ─────────────────────────────────────────────────────────────────────────────
# FILE 1: EC_MB_039_S2.xlsx — Loans to Household
# ─────────────────────────────────────────────────────────────────────────────
def explore_household_loans():
    section("FILE 1: EC_MB_039_S2.xlsx — Loans to Household by Institution")

    path = DATASET_DIR / "EC_MB_039_S2.xlsx"
    wb = openpyxl.load_workbook(path)
    ws = wb["Quarterly"]

    print(f"  Sheets  : {wb.sheetnames}")
    print(f"  Size    : {ws.max_row} rows × {ws.max_column} cols")

    # Read all rows into a list
    all_rows = list(ws.iter_rows(values_only=True))

    # Row 6 is the header (quarters), rows 7+ are data
    header_row = all_rows[5]   # 0-indexed row 5 = spreadsheet row 6

    # Quarter labels have trailing " r" (revised) or spaces — strip for clean display
    def clean_q(v):
        """Strip trailing whitespace and 'r' revision marker from quarter label."""
        s = str(v).strip()
        # Remove trailing " r" or " r " patterns
        if s.endswith(" r"):
            s = s[:-2].strip()
        return s

    # Build raw quarters (original values) and cleaned labels
    raw_quarters  = [v for v in header_row if v and str(v).startswith("Q")]
    clean_quarters = [clean_q(v) for v in raw_quarters]
    # Map clean label → original header value (for DataFrame column lookup)
    q_orig_map = {clean_q(v): v for v in raw_quarters}

    print(f"\n  Available quarters ({len(clean_quarters)} total):")
    print(f"    Oldest : {clean_quarters[-1]}")
    print(f"    Latest : {clean_quarters[0]}")

    # Find which quarters fall in 2022-2024 and 2026
    focus_2022_2024 = [q for q in clean_quarters if any(str(y) in q for y in [2022, 2023, 2024])]
    focus_2026      = [q for q in clean_quarters if "2026" in q]
    focus_2025      = [q for q in clean_quarters if "2025" in q]

    print(f"\n  2022–2024 quarters available : {focus_2022_2024}")
    print(f"  2025 quarters available      : {focus_2025}")
    print(f"  2026 quarters available      : {focus_2026 if focus_2026 else '❌ NONE'}")

    # Build a clean DataFrame — use cleaned labels as column names
    col_start = None
    for idx, v in enumerate(header_row):
        if v and str(v).startswith("Q"):
            col_start = idx
            break

    rows_data = []
    for row in all_rows[6:]:   # data starts at spreadsheet row 7
        label = " | ".join(str(v) for v in row[:2] if v)
        vals = {}
        for i in range(col_start, ws.max_column):
            if i < len(row) and header_row[i] is not None and str(header_row[i]).startswith("Q"):
                vals[clean_q(header_row[i])] = row[i]
        if label:
            rows_data.append({"label": label, **vals})

    df = pd.DataFrame(rows_data).set_index("label")

    subsection("Full Data Table (all rows, key quarters only)")

    # Select representative quarters for printing and sort chronologically
    key_q = [q for q in clean_quarters if any(
        yr in q for yr in ["2022", "2023", "2024", "2025"]
    )]

    def q_sort_key(q):
        # e.g. "Q3/2024" → (2024, 3)
        parts = q.strip("Q").split("/")
        return (int(parts[1]), int(parts[0]))

    key_q_sorted = sorted(key_q, key=q_sort_key)

    display_df = df[[q for q in key_q_sorted if q in df.columns]]
    print(display_df.to_string())

    subsection("Key Metrics: 2022 Q1 vs 2024 Q4 vs Latest (Q2/2025)")

    for label in df.index:
        try:
            v_2022   = df.loc[label, "Q1/2022"] if "Q1/2022" in df.columns else None
            v_2024   = df.loc[label, "Q4/2024"] if "Q4/2024" in df.columns else None
            v_latest = df.loc[label, "Q2/2025"] if "Q2/2025" in df.columns else None
            if all(isinstance(v, (int, float)) for v in [v_2022, v_2024, v_latest]):
                chg = ((v_latest - v_2022) / v_2022 * 100) if v_2022 else None
                print(f"  {label[:55]:<55} | Q1/2022: {v_2022:>12,.0f} | Q4/2024: {v_2024:>12,.0f} | Q2/2025: {v_latest:>12,.0f} | Chg: {chg:+.1f}%")
        except Exception:
            pass

    subsection("Coverage Summary")
    print("  ✅ 2022 : Full (Q1–Q4)")
    print("  ✅ 2023 : Full (Q1–Q4)")
    print("  ✅ 2024 : Full (Q1–Q4)")
    print("  ✅ 2025 : Q1–Q2 only")
    print("  ❌ 2026 : NOT AVAILABLE (last update Apr 2026, data only to Q2/2025)")
    print("\n  → Use Q2/2025 as the closest available 2026 proxy")

    return df, clean_quarters


# ─────────────────────────────────────────────────────────────────────────────
# FILE 2: LoanSurveyData-2026-Q1.xlsx — Senior Loan Officer Survey
# ─────────────────────────────────────────────────────────────────────────────
def explore_loan_survey():
    section("FILE 2: LoanSurveyData-2026-Q1.xlsx — Senior Loan Officer Survey")

    path = DATASET_DIR / "LoanSurveyData-2026-Q1.xlsx"
    wb = openpyxl.load_workbook(path)

    print(f"  Sheets  : {wb.sheetnames}")

    # ── Metadata ──────────────────────────────────────────────────────────────
    ws_meta = wb["Metadata_ENG"]
    subsection("Metadata (English)")
    for row in ws_meta.iter_rows(min_row=1, max_row=19, values_only=True):
        if row[0] and row[1]:
            print(f"  {str(row[0]):<30} : {row[1]}")

    # ── Last 3 months sheet ───────────────────────────────────────────────────
    ws = wb["Last 3 months"]
    header = [cell.value for cell in ws[1]]

    all_quarters = [v for v in header if isinstance(v, str) and v.startswith("Q") and "-" in v]
    focus_q = [q for q in all_quarters if any(
        yr in q for yr in ["22", "23", "24", "25", "26"]
    )]

    subsection(f"Available quarters: {all_quarters[0]} → {all_quarters[-1]}  ({len(all_quarters)} quarters)")
    print(f"  Focus quarters (2022–2026): {focus_q}")

    # ── Map section headers ───────────────────────────────────────────────────
    subsection("Section / Metric Map (what can be extracted)")

    col_map = {q: header.index(q) for q in all_quarters if q in header}

    sections_found = []
    for i, row in enumerate(ws.iter_rows(min_row=1, max_row=275, values_only=True), start=1):
        # Section header rows: col[1] is not None and col[2] is a number
        if row[1] is not None and row[1] != "" and isinstance(row[2], (int, float)):
            sections_found.append((i, row[1], row[2], row[3]))
        elif row[1] is not None and row[1] != "" and row[2] is None and row[3] is None:
            if str(row[1]) in ("Corporate loans", "Consumer loans"):
                sections_found.append((i, f"── CATEGORY: {row[1]} ──", "", ""))

    print(f"\n  {'Row':<5} {'Category / Section':<30} {'#':<4} {'Metric'}")
    print(f"  {'─'*5} {'─'*30} {'─'*4} {'─'*30}")
    for r, cat, num, metric in sections_found:
        print(f"  {r:<5} {str(cat):<30} {str(num):<4} {str(metric)}")

    # ── Consumer loans section: extract key metrics ───────────────────────────
    subsection("Consumer Loans — Key Metrics (DI values, 2022–2026)")

    focus_cols = ["Q1-22","Q2-22","Q3-22","Q4-22",
                  "Q1-23","Q2-23","Q3-23","Q4-23",
                  "Q1-24","Q2-24","Q3-24","Q4-24",
                  "Q1-25","Q2-25","Q3-25","Q4-25","Q1-26"]
    col_idx = {q: header.index(q) for q in focus_cols if q in header}

    def get_row(row_num):
        row = next(ws.iter_rows(min_row=row_num, max_row=row_num, values_only=True))
        return {q: (round(row[idx], 2) if isinstance(row[idx], (int, float)) else row[idx])
                for q, idx in col_idx.items()}

    metrics = {
        "9 | Approval ratio — Housing":        128,
        "9 | Approval ratio — Credit card":    129,
        "9 | Approval ratio — Auto leasing":   130,
        "9 | Approval ratio — Other (Personal)": 131,
        "10 | Credit standards — Housing":     133,
        "10 | Credit standards — Credit card": 134,
        "10 | Credit standards — Auto leasing":135,
        "10 | Credit standards — Other":       136,
        "11 | Willingness — Housing":          138,
        "11 | Willingness — Credit card":      139,
        "11 | Willingness — Auto leasing":     140,
        "11 | Willingness — Other (Personal)": 141,
        "16 | Demand — Housing":               219,
        "16 | Demand — Credit card":           220,
        "16 | Demand — Auto leasing":          221,
        "16 | Demand — Other (Personal)":      222,
        "18 | Loan quality — Housing":         271,
        "18 | Loan quality — Credit card":     272,
        "18 | Loan quality — Auto leasing":    273,
        "18 | Loan quality — Other (Personal)":274,
    }

    records = []
    for name, row_num in metrics.items():
        d = get_row(row_num)
        d["metric"] = name
        records.append(d)

    df_survey = pd.DataFrame(records).set_index("metric")

    # Print by period groups
    period_groups = {
        "2022 (Baseline)": ["Q1-22","Q2-22","Q3-22","Q4-22"],
        "2023":            ["Q1-23","Q2-23","Q3-23","Q4-23"],
        "2024":            ["Q1-24","Q2-24","Q3-24","Q4-24"],
        "2025":            ["Q1-25","Q2-25","Q3-25","Q4-25"],
        "2026 Q1":         ["Q1-26"],
    }

    for period_label, cols in period_groups.items():
        avail = [c for c in cols if c in df_survey.columns]
        if not avail:
            continue
        print(f"\n  ── {period_label} ──")
        sub = df_survey[avail]
        print(sub.to_string())

    # ── Next 3 months (forward guidance) ─────────────────────────────────────
    subsection("Next 3 months sheet — Forward Guidance")
    ws_next = wb["Next 3 months"]
    print(f"  Rows: {ws_next.max_row}  Cols: {ws_next.max_column}")
    header_next = [cell.value for cell in ws_next[1]]
    q_next = [v for v in header_next if isinstance(v, str) and v.startswith("Q") and "-" in v]
    print(f"  Range: {q_next[0]} → {q_next[-1]}")
    print("  Contains: Forward-looking DI expectations for next quarter")
    print("  → Can be used to predict what lenders EXPECTED would happen next")

    subsection("Coverage Summary")
    print("  ✅ 2022 : Full (Q1–Q4) — both outturn and forward guidance")
    print("  ✅ 2023 : Full (Q1–Q4)")
    print("  ✅ 2024 : Full (Q1–Q4)")
    print("  ✅ 2025 : Full (Q1–Q4)")
    print("  ✅ 2026 : Q1/2026 available (latest release)")
    print("\n  → BEST DATASET for 2022 vs 2026 direct comparison")

    return df_survey


# ─────────────────────────────────────────────────────────────────────────────
# FILE 3: table-mpc-2026-2-dw49y0B5.xlsx — MPC Policy Rate Decisions
# ─────────────────────────────────────────────────────────────────────────────
def explore_policy_rate():
    section("FILE 3: table-mpc-2026-2-dw49y0B5.xlsx — MPC Policy Rate Decisions")

    path = DATASET_DIR / "table-mpc-2026-2-dw49y0B5.xlsx"
    wb = openpyxl.load_workbook(path)
    ws = wb["Sheet1"]

    print(f"  Sheets  : {wb.sheetnames}")
    print(f"  Size    : {ws.max_row} rows × {ws.max_column} cols")

    # Parse the data — columns: col C = Date (datetime), col G = Decision (ENG),
    # col H = Policy Rate (%)
    records = []
    for row in ws.iter_rows(min_row=3, max_row=ws.max_row, values_only=True):
        date_val   = row[2]   # col C: English date
        decision   = row[6]   # col G: Hold / Raise / Cut
        rate       = row[7]   # col H: policy rate %
        votes_hold = row[8]   # col I: votes to hold
        votes_r25  = row[9]   # col J: votes raise 25bps
        votes_r50  = row[10]  # col K: votes raise 50bps
        votes_c25  = row[11]  # col L: votes cut 25bps

        if isinstance(date_val, datetime) and isinstance(rate, (int, float)):
            records.append({
                "date":       date_val,
                "year":       date_val.year,
                "decision":   str(decision).strip() if decision else "",
                "rate":       float(rate),
                "votes_hold": votes_hold,
                "votes_r25":  votes_r25,
                "votes_r50":  votes_r50,
                "votes_c25":  votes_c25,
            })

    df_mpc = pd.DataFrame(records)

    subsection(f"Full Date Range: {df_mpc['date'].min().date()} → {df_mpc['date'].max().date()}")
    print(f"  Total MPC meetings in dataset: {len(df_mpc)}")

    subsection("All Decisions 2022–2026")
    mask = df_mpc["year"].isin([2022, 2023, 2024, 2025, 2026])
    df_focus = df_mpc[mask].reset_index(drop=True)
    print(f"\n  {'Date':<14} {'Decision':<30} {'Rate %':>7} {'Votes (Hold/R25/R50/C25)'}")
    print(f"  {'─'*14} {'─'*30} {'─'*7} {'─'*28}")
    prev_rate = None
    for _, r in df_focus.iterrows():
        chg = ""
        if prev_rate is not None and r["rate"] != prev_rate:
            diff = r["rate"] - prev_rate
            chg = f"  ← {diff:+.2f}%"
        print(f"  {str(r['date'].date()):<14} {r['decision']:<30} {r['rate']:>7.2f}%{chg}")
        prev_rate = r["rate"]

    subsection("Rate Cycle Summary (2022–2026)")
    rate_2022_start = df_mpc[df_mpc["year"] == 2022]["rate"].iloc[0]
    rate_2022_end   = df_mpc[df_mpc["year"] == 2022]["rate"].iloc[-1]
    rate_2023_end   = df_mpc[df_mpc["year"] == 2023]["rate"].iloc[-1]
    rate_2024_end   = df_mpc[df_mpc["year"] == 2024]["rate"].iloc[-1]
    rate_latest     = df_mpc["rate"].iloc[-1]
    rate_peak       = df_mpc["rate"].max()
    peak_date       = df_mpc.loc[df_mpc["rate"].idxmax(), "date"].date()

    n_hike = df_focus[df_focus["decision"].str.contains("Raise", na=False)].shape[0]
    n_cut  = df_focus[df_focus["decision"].str.contains("Cut", na=False)].shape[0]
    n_hold = df_focus[df_focus["decision"].str.contains("Hold", na=False)].shape[0]

    print(f"  Rate at start of 2022   : {rate_2022_start:.2f}%")
    print(f"  Rate at end of 2022     : {rate_2022_end:.2f}%")
    print(f"  Rate at end of 2023     : {rate_2023_end:.2f}%")
    print(f"  Rate at end of 2024     : {rate_2024_end:.2f}%")
    print(f"  Peak rate               : {rate_peak:.2f}% (on {peak_date})")
    print(f"  Latest rate             : {rate_latest:.2f}% (as of {df_mpc['date'].iloc[-1].date()})")
    print(f"  Total hikes 2022–2026   : {n_hike}")
    print(f"  Total cuts  2022–2026   : {n_cut}")
    print(f"  Total holds 2022–2026   : {n_hold}")
    print(f"  Net change 2022→latest  : {rate_latest - rate_2022_start:+.2f}%")

    subsection("Coverage Summary")
    years_in_data = sorted(df_mpc["year"].unique())
    for yr in [2022, 2023, 2024, 2025, 2026]:
        n = (df_mpc["year"] == yr).sum()
        mark = "✅" if n > 0 else "❌"
        print(f"  {mark} {yr} : {n} meeting(s) in dataset")

    return df_mpc, df_focus


# ─────────────────────────────────────────────────────────────────────────────
# CROSS-FILE SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
def cross_file_summary(df_hl, quarters_hl, df_survey, df_mpc, df_focus):
    section("CROSS-FILE SUMMARY — What Each File Contributes to the Analysis")

    subsection("Date Coverage Matrix")
    print(f"  {'Dataset':<45} {'2022':^6} {'2023':^6} {'2024':^6} {'2025':^6} {'2026':^6}")
    print(f"  {'─'*45} {'─'*6} {'─'*6} {'─'*6} {'─'*6} {'─'*6}")

    rows = [
        ("EC_MB_039_S2  (Household Loans)",       "✅","✅","✅","Q1-Q2","❌"),
        ("Loan Survey   (DI by product/lender)",  "✅","✅","✅","✅",   "Q1"),
        ("MPC Policy Rate (meeting decisions)",   "✅","✅","✅","✅",   "✅"),
    ]
    for r in rows:
        print(f"  {r[0]:<45} {r[1]:^6} {r[2]:^6} {r[3]:^6} {r[4]:^6} {r[5]:^6}")

    subsection("What Each File Can Answer")
    qa = [
        ("FILE 1 — EC_MB_039_S2",
         ["Bank vs. non-bank loan volume in absolute Baht",
          "Household debt-to-GDP ratio (quarterly)",
          "Which institution type grew or shrank",
          "⚠️  Cannot show: per-customer account counts, 2026 data"]),
        ("FILE 2 — Senior Loan Officer Survey",
         ["Whether banks are tightening or easing standards (by product)",
          "Whether lenders are approving more or fewer applications",
          "Consumer demand for each loan type",
          "Loan quality trends (NPL direction)",
          "Non-bank vs. bank willingness to lend",
          "Forward-looking guidance (Next 3 months sheet)",
          "✅ Full 2022–2026 coverage"]),
        ("FILE 3 — MPC Policy Rate",
         ["Exact dates of every rate hike and cut",
          "Rate level at any point in 2022–2026",
          "Voting breakdown (unanimous vs. split decisions)",
          "Timeline anchor for: when tightening started → use to correlate with DI shifts",
          "✅ Full 2022–2026 coverage"]),
    ]
    for fname, points in qa:
        print(f"\n  {fname}")
        for p in points:
            print(f"    • {p}")

    subsection("Key Numbers to Highlight in Report")

    # Policy rate change
    r_start = df_mpc[df_mpc["year"] == 2022]["rate"].iloc[0]
    r_peak  = df_mpc["rate"].max()
    r_latest= df_mpc["rate"].iloc[-1]
    print(f"\n  Policy Rate: {r_start:.2f}% (Jan 2022) → {r_peak:.2f}% (peak) → {r_latest:.2f}% (latest)")

    # Household loans change
    try:
        bank_q1_2022 = df_hl.loc[df_hl.index.str.contains("Commercial Bank", case=False), "Q1/2022"].values[0]
        bank_q2_2025 = df_hl.loc[df_hl.index.str.contains("Commercial Bank", case=False), "Q2/2025"].values[0]
        cf_q1_2022   = df_hl.loc[df_hl.index.str.contains("Credit Card", case=False), "Q1/2022"].values[0]
        cf_q2_2025   = df_hl.loc[df_hl.index.str.contains("Credit Card", case=False), "Q2/2025"].values[0]
        print(f"  Commercial Bank loans: {bank_q1_2022:>12,.0f} (Q1/2022) → {bank_q2_2025:>12,.0f} (Q2/2025)  Δ {(bank_q2_2025-bank_q1_2022)/bank_q1_2022*100:+.1f}%")
        print(f"  Consumer Finance loans:{cf_q1_2022:>12,.0f} (Q1/2022) → {cf_q2_2025:>12,.0f} (Q2/2025)  Δ {(cf_q2_2025-cf_q1_2022)/cf_q1_2022*100:+.1f}%")
    except Exception as e:
        print(f"  (Could not compute loan change: {e})")

    # Survey: worst tightening
    try:
        std_other = df_survey.loc["10 | Credit standards — Other"]
        worst_q = std_other.idxmin()
        worst_v = std_other.min()
        print(f"  Tightest credit standard (Other Personal Loans): {worst_v:.1f} DI at {worst_q}")
    except Exception:
        pass

    subsection("Data Gaps — What You Still Need")
    print("  ❌ Interest rates (MLR/MRR) for 2024–2026")
    print("     → The BOT Loan Rate Excel stops at June 2023")
    print("     → Action: email DMD-FIDataT@bot.or.th OR scrape from interest-rate.html")
    print()
    print("  ❌ Household loan balance for Q3/2025, Q4/2025, Q1/2026")
    print("     → EC_MB_039_S2 stops at Q2/2025")
    print("     → Action: wait for BOT update (usually ~6 months lag) or use Q2/2025 as proxy")
    print()
    print("  ❌ CPI, GDP, Labour data for 2026")
    print("     → Hosted externally (TPSO, NESDC, NSO)")
    print("     → Action: download directly from those agency websites")


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\n{'#'*70}")
    print("  BOT DATASET EXPLORER — NCB PSI Analysis")
    print(f"  Run: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"{'#'*70}")

    df_hl, quarters_hl    = explore_household_loans()
    df_survey             = explore_loan_survey()
    df_mpc, df_focus      = explore_policy_rate()
    cross_file_summary(df_hl, quarters_hl, df_survey, df_mpc, df_focus)

    print(f"\n{'#'*70}")
    print("  EXPLORATION COMPLETE")
    print(f"  Files read from: {DATASET_DIR}")
    print(f"{'#'*70}\n")
