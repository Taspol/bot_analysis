"""
NCB External Factor Analysis — Bank of Thailand Data (2022–2026)
Visualizes key drivers behind PSI shifts in:
  1. Number of consumer finance accounts per customer (INCREASING)
  2. Number of bank accounts per customer (DECREASING)
  3. Approval ratio (account/enquiry per user) (INCREASING)

Sources:
  - BOT Senior Loan Officer Survey: LoanSurveyData-2026-Q1.xlsx
  - BOT Household Loans by Institution: EC_MB_039_S2
"""

import matplotlib
matplotlib.use("Agg")  # non-interactive backend for file output

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import openpyxl
from pathlib import Path

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE = Path("/Users/Taspol/Documents/bot_data_analysis")
XLSX = Path(
    "/Users/Taspol/.claude/projects/-Users-Taspol-Documents-bot-data-analysis"
    "/5c5504c3-111a-4e31-8bcc-67c684e6507f/tool-results"
    "/webfetch-1781409181710-hcou8q.xlsx"
)
OUT = BASE / "charts"
OUT.mkdir(exist_ok=True)

# ── Style ──────────────────────────────────────────────────────────────────────
COLORS = {
    "bank_blue":    "#1A5276",
    "nonbank_red":  "#C0392B",
    "housing":      "#2E86C1",
    "credit_card":  "#E74C3C",
    "auto":         "#27AE60",
    "other":        "#8E44AD",
    "positive":     "#27AE60",
    "negative":     "#E74C3C",
    "neutral":      "#95A5A6",
    "bg":           "#F8F9FA",
    "grid":         "#DEE2E6",
}

plt.rcParams.update({
    "font.family":       "sans-serif",
    "axes.facecolor":    COLORS["bg"],
    "figure.facecolor":  "white",
    "axes.grid":         True,
    "grid.color":        COLORS["grid"],
    "grid.linewidth":    0.6,
    "axes.spines.top":   False,
    "axes.spines.right": False,
    "axes.titlesize":    13,
    "axes.labelsize":    10,
    "xtick.labelsize":   8,
    "ytick.labelsize":   9,
    "legend.fontsize":   8,
    "legend.framealpha": 0.9,
})

# ── Quarter labels used throughout ───────────────────────────────────────────
QUARTERS = [
    "Q1-22","Q2-22","Q3-22","Q4-22",
    "Q1-23","Q2-23","Q3-23","Q4-23",
    "Q1-24","Q2-24","Q3-24","Q4-24",
    "Q1-25","Q2-25","Q3-25","Q4-25",
    "Q1-26",
]
Q_SHORT = [q.replace("-","/'") for q in QUARTERS]  # e.g. "Q1/'22"

# ── Load Credit Conditions Survey ─────────────────────────────────────────────
def load_survey() -> dict[str, pd.Series]:
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["Last 3 months"]

    header = [cell.value for cell in ws[1]]
    col_idx = {q: header.index(q) for q in QUARTERS if q in header}

    def row_series(row_num: int) -> pd.Series:
        row = next(ws.iter_rows(min_row=row_num, max_row=row_num, values_only=True))
        data = {}
        for q, idx in col_idx.items():
            v = row[idx]
            data[q] = float(v) if isinstance(v, (int, float)) and v != "" else np.nan
        return pd.Series(data, name=row_num)

    return {
        # Consumer loans — Approval ratio (Section 9)
        "app_housing":    row_series(128),
        "app_card":       row_series(129),
        "app_auto":       row_series(130),
        "app_other":      row_series(131),
        # Consumer loans — Credit standards (Section 10)
        "std_housing":    row_series(133),
        "std_card":       row_series(134),
        "std_auto":       row_series(135),
        "std_other":      row_series(136),
        # Consumer loans — Willingness to extend (Section 11)
        "will_housing":   row_series(138),
        "will_card":      row_series(139),
        "will_auto":      row_series(140),
        "will_other":     row_series(141),
        # Consumer loans — Demand (Section 16)
        "dem_housing":    row_series(219),
        "dem_card":       row_series(220),
        "dem_auto":       row_series(221),
        "dem_other":      row_series(222),
        # Consumer loans — Loan quality (Section 18)
        "qual_housing":   row_series(271),
        "qual_card":      row_series(272),
        "qual_auto":      row_series(273),
        "qual_other":     row_series(274),
    }


# ── Household loans by institution (EC_MB_039_S2 — rendered Q1/24–Q2/25) ─────
HOUSEHOLD_LOANS = {
    "period": ["Q1-24","Q2-24","Q3-24","Q4-24","Q1-25","Q2-25"],
    "commercial_bank":   [6_333_352, 6_278_738, 6_228_841, 6_209_289, 6_141_247, 6_115_423],
    "dep_sfi":           [4_418_992, 4_423_520, 4_454_370, 4_497_357, 4_496_709, 4_495_795],
    "credit_card_lease": [1_964_043, 1_972_374, 1_958_552, 1_965_341, 1_939_480, 1_939_836],
    "total":             [16_370_724,16_359_957,16_357_136,16_425_623,16_313_738,16_308_809],
    "hh_gdp_ratio":      [90.4, 89.4, 88.5, 87.9, 86.7, 86.3],
}
HL = pd.DataFrame(HOUSEHOLD_LOANS)

# ── Helper: bar-colour by sign ────────────────────────────────────────────────
def bar_colors(series: pd.Series) -> list[str]:
    return [COLORS["positive"] if v >= 0 else COLORS["negative"] for v in series]


def zero_line(ax):
    ax.axhline(0, color="#2C3E50", linewidth=1.2, linestyle="--", alpha=0.7, zorder=3)


def x_ticks(ax, n=17):
    ax.set_xticks(range(n))
    ax.set_xticklabels(QUARTERS, rotation=45, ha="right", fontsize=7.5)


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 1 — Household loans by institution (2024–2025)
# ══════════════════════════════════════════════════════════════════════════════
def fig_household_loans(surveys: dict) -> Path:
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle(
        "Figure 1 — Household Loans by Institution & Debt-to-GDP (BOT EC_MB_039_S2)",
        fontsize=14, fontweight="bold", y=1.01,
    )

    periods = HL["period"]
    x = np.arange(len(periods))
    w = 0.27

    ax = axes[0]
    ax.bar(x - w,   HL["commercial_bank"]   / 1e6, w, label="Commercial Banks",       color=COLORS["bank_blue"],   alpha=0.85)
    ax.bar(x,       HL["dep_sfi"]           / 1e6, w, label="Specialized FIs (SFI)",  color="#2980B9",             alpha=0.85)
    ax.bar(x + w,   HL["credit_card_lease"] / 1e6, w, label="Consumer Finance (Non-bank)", color=COLORS["nonbank_red"], alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels(periods, rotation=30, ha="right")
    ax.set_ylabel("Loans Outstanding (Trillion Baht)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.1f}T"))
    ax.set_title("Outstanding Household Loans by Lender Type")
    ax.legend()

    # Annotate % change for commercial bank
    pct = (HL["commercial_bank"].iloc[-1] - HL["commercial_bank"].iloc[0]) / HL["commercial_bank"].iloc[0] * 100
    ax.annotate(
        f"Banks: {pct:+.1f}% in 5Q",
        xy=(x[-1] - w, HL["commercial_bank"].iloc[-1] / 1e6),
        xytext=(-30, 12), textcoords="offset points",
        fontsize=8, color=COLORS["bank_blue"], fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=COLORS["bank_blue"], lw=1.2),
    )

    ax2 = axes[1]
    ax2.plot(periods, HL["hh_gdp_ratio"], marker="o", color="#E67E22",
             linewidth=2.2, markersize=7, label="Household Debt / GDP (%)")
    ax2.fill_between(range(len(periods)), HL["hh_gdp_ratio"],
                     alpha=0.12, color="#E67E22")
    for i, v in enumerate(HL["hh_gdp_ratio"]):
        ax2.annotate(f"{v}%", (i, v), textcoords="offset points",
                     xytext=(0, 8), ha="center", fontsize=8, fontweight="bold")
    ax2.set_xticks(range(len(periods)))
    ax2.set_xticklabels(periods, rotation=30, ha="right")
    ax2.set_ylabel("Household Debt / GDP (%)")
    ax2.set_title("Household Debt-to-GDP Ratio — Declining Leverage")
    ax2.set_ylim(84, 92)
    ax2.legend()

    fig.tight_layout()
    path = OUT / "fig1_household_loans.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 2 — Credit Standards Tightening (Why bank accounts ↓)
# ══════════════════════════════════════════════════════════════════════════════
def fig_credit_standards(s: dict) -> Path:
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.suptitle(
        "Figure 2 — BOT Senior Loan Officer Survey: Credit Standards by Product\n"
        "(DI < 0 = Tightening  |  DI > 0 = Easing)",
        fontsize=13, fontweight="bold", y=1.01,
    )

    specs = [
        (axes[0, 0], s["std_housing"], "Housing Loans", COLORS["housing"]),
        (axes[0, 1], s["std_card"],    "Credit Card Loans", COLORS["credit_card"]),
        (axes[1, 0], s["std_auto"],    "Auto Leasing Loans", COLORS["auto"]),
        (axes[1, 1], s["std_other"],   "Other Consumer Loans\n(Personal Loans)", COLORS["other"]),
    ]

    for ax, series, title, color in specs:
        vals = series.values
        colors = [color if v >= 0 else COLORS["negative"] for v in vals]
        bars = ax.bar(range(17), vals, color=colors, alpha=0.82, edgecolor="white", linewidth=0.5)
        zero_line(ax)
        x_ticks(ax)
        ax.set_title(title, fontweight="bold")
        ax.set_ylabel("Diffusion Index")

        # Shade the heavy-tightening zone (2023-2024)
        ax.axvspan(8, 12, alpha=0.08, color="red", label="Heavy tightening zone")

        # Annotate the min
        min_i = int(np.nanargmin(vals))
        ax.annotate(
            f"Peak tight\n{vals[min_i]:.1f}",
            xy=(min_i, vals[min_i]),
            xytext=(0, -28), textcoords="offset points",
            ha="center", fontsize=7.5, color="red", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="red", lw=1),
        )

    pos_patch = mpatches.Patch(color=COLORS["positive"], label="Easing (DI > 0)", alpha=0.8)
    neg_patch = mpatches.Patch(color=COLORS["negative"], label="Tightening (DI < 0)", alpha=0.8)
    zone_patch = mpatches.Patch(color="red", alpha=0.15, label="Heavy tightening zone (Q1-24 – Q4-24)")
    fig.legend(handles=[pos_patch, neg_patch, zone_patch],
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.03))

    fig.tight_layout()
    path = OUT / "fig2_credit_standards.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 3 — Approval Ratio Collapse at Banks (Why accounts ↓)
# ══════════════════════════════════════════════════════════════════════════════
def fig_approval_ratio(s: dict) -> Path:
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.suptitle(
        "Figure 3 — Approval Ratio per Loan Type\n"
        "(DI > 0 = More Approved  |  DI < 0 = More Rejected)",
        fontsize=13, fontweight="bold", y=1.01,
    )

    specs = [
        (axes[0, 0], s["app_housing"], "Housing Loans",            COLORS["housing"]),
        (axes[0, 1], s["app_card"],    "Credit Card Loans",         COLORS["credit_card"]),
        (axes[1, 0], s["app_auto"],    "Auto Leasing Loans",        COLORS["auto"]),
        (axes[1, 1], s["app_other"],   "Other Consumer Loans\n(Personal Loans)", COLORS["other"]),
    ]

    for ax, series, title, color in specs:
        vals = series.values
        colors = [COLORS["positive"] if v >= 0 else COLORS["negative"] for v in vals]
        ax.bar(range(17), vals, color=colors, alpha=0.82, edgecolor="white", linewidth=0.5)
        zero_line(ax)
        x_ticks(ax)
        ax.set_title(title, fontweight="bold")
        ax.set_ylabel("Diffusion Index")

        # Shade the collapse zone
        neg_mask = [i for i, v in enumerate(vals) if not np.isnan(v) and v < -10]
        if neg_mask:
            ax.axvspan(min(neg_mask) - 0.5, max(neg_mask) + 0.5,
                       alpha=0.08, color="red", label="Rejection zone")

    pos_patch = mpatches.Patch(color=COLORS["positive"], label="Net approvals (DI > 0)", alpha=0.8)
    neg_patch = mpatches.Patch(color=COLORS["negative"], label="Net rejections (DI < 0)", alpha=0.8)
    fig.legend(handles=[pos_patch, neg_patch],
               loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.02))

    fig.tight_layout()
    path = OUT / "fig3_approval_ratio.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 4 — Demand vs Willingness: Why consumer finance accounts ↑
# ══════════════════════════════════════════════════════════════════════════════
def fig_demand_vs_willingness(s: dict) -> Path:
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle(
        "Figure 4 — Consumer Loan Demand vs. Lender Willingness (Other Consumer Loans)\n"
        "High demand + bank rejection → customers pile into non-bank consumer finance",
        fontsize=12, fontweight="bold", y=1.02,
    )

    # Left: Demand for other consumer loans vs credit standards
    ax = axes[0]
    ax.plot(range(17), s["dem_other"].values,  marker="o", color=COLORS["other"],
            linewidth=2, markersize=6, label="Loan Demand DI (other consumer loans)")
    ax.plot(range(17), s["std_other"].values,  marker="s", color=COLORS["negative"],
            linewidth=2, markersize=6, linestyle="--", label="Credit Standards DI (tighter < 0)")
    zero_line(ax)
    x_ticks(ax)
    ax.set_ylabel("Diffusion Index")
    ax.set_title("Demand Persists While Banks Tighten\n(Other Consumer / Personal Loans)")
    ax.legend()
    # Annotate the divergence
    ax.annotate(
        "Gap widens:\nDemand stays ↑\nStandards crash ↓",
        xy=(9, s["std_other"].values[9]),
        xytext=(11.5, 10),
        fontsize=8, color="#2C3E50",
        arrowprops=dict(arrowstyle="->", color="#2C3E50", lw=1.2),
    )

    # Right: Willingness to extend — all loan types
    ax2 = axes[1]
    ax2.plot(range(17), s["will_housing"].values, marker="o", color=COLORS["housing"],
             linewidth=1.8, markersize=5, label="Housing")
    ax2.plot(range(17), s["will_card"].values,    marker="s", color=COLORS["credit_card"],
             linewidth=1.8, markersize=5, label="Credit Card")
    ax2.plot(range(17), s["will_auto"].values,    marker="^", color=COLORS["auto"],
             linewidth=1.8, markersize=5, label="Auto Leasing")
    ax2.plot(range(17), s["will_other"].values,   marker="D", color=COLORS["other"],
             linewidth=1.8, markersize=5, label="Other Consumer Loans")
    zero_line(ax2)
    x_ticks(ax2)
    ax2.set_ylabel("Diffusion Index")
    ax2.set_title("Lender Willingness to Extend Loans\n(Positive = Non-banks still lending)")
    ax2.legend()

    fig.tight_layout()
    path = OUT / "fig4_demand_vs_willingness.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 5 — Loan Quality Deterioration (Root cause triggering bank pullback)
# ══════════════════════════════════════════════════════════════════════════════
def fig_loan_quality(s: dict) -> Path:
    fig, ax = plt.subplots(figsize=(13, 5.5))
    fig.suptitle(
        "Figure 5 — Loan Quality Deterioration by Product (BOT Loan Officer Survey)\n"
        "DI < 0 = Quality Worsening — This triggered bank credit tightening from 2023 onward",
        fontsize=12, fontweight="bold",
    )

    x = np.arange(17)
    ax.plot(x, s["qual_housing"].values, marker="o", color=COLORS["housing"],
            linewidth=2, markersize=6, label="Housing Loans")
    ax.plot(x, s["qual_card"].values,    marker="s", color=COLORS["credit_card"],
            linewidth=2, markersize=6, label="Credit Card Loans")
    ax.plot(x, s["qual_auto"].values,    marker="^", color=COLORS["auto"],
            linewidth=2, markersize=6, label="Auto Leasing Loans")
    ax.plot(x, s["qual_other"].values,   marker="D", color=COLORS["other"],
            linewidth=2, markersize=6, label="Other Consumer Loans")

    zero_line(ax)
    x_ticks(ax, 17)
    ax.set_ylabel("Diffusion Index (DI)")
    ax.legend(loc="lower left")

    # Shade the quality crash zone
    ax.axvspan(8, 12, alpha=0.1, color="red", label="Quality crash zone")
    ax.annotate(
        "Quality crash\n2024:\nCC: −21.6\nHousing: −21.2\nOther: −19.5",
        xy=(9, -21), xytext=(13, -30),
        fontsize=8, color="red", fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="red", lw=1.2),
    )

    fig.tight_layout()
    path = OUT / "fig5_loan_quality.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 6 — Approval Ratio (Account/Enquiry) Narrative
# ══════════════════════════════════════════════════════════════════════════════
def fig_approval_narrative(s: dict) -> Path:
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle(
        "Figure 6 — Why Approval Ratio (Account/Enquiry per User) Is INCREASING\n"
        "Auto leasing rebounds + non-bank 'other loans' willingness stays positive",
        fontsize=12, fontweight="bold", y=1.02,
    )

    # Left: Auto leasing — approval ratio recovery
    ax = axes[0]
    vals_auto_app = s["app_auto"].values
    vals_auto_will = s["will_auto"].values
    colors_app  = bar_colors(pd.Series(vals_auto_app))
    ax.bar(np.arange(17) - 0.2, vals_auto_app,  0.4, color=colors_app, alpha=0.75,
           label="Approval Ratio DI", edgecolor="white")
    ax.plot(range(17), vals_auto_will, marker="^", color=COLORS["auto"],
            linewidth=2, markersize=6, label="Willingness to Lend DI")
    zero_line(ax)
    x_ticks(ax)
    ax.set_ylabel("Diffusion Index")
    ax.set_title("Auto Leasing: Collapsed Approvals → Recovery\n(Non-bank auto lenders drive Q4/2024 rebound)")
    ax.legend()
    ax.annotate("Recovery\n+26.7", xy=(15, 26.7), xytext=(12, 38),
                fontsize=8, color=COLORS["auto"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=COLORS["auto"]))
    ax.annotate("Collapse\n−38.8", xy=(9, -38.8), xytext=(6, -50),
                fontsize=8, color="red", fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="red"))

    # Right: Mix-shift mechanism summary (horizontal bar chart)
    ax2 = axes[1]
    categories = [
        "Housing\nApproval",
        "Credit Card\nApproval (2025)",
        "Auto Leasing\nApproval (2025)",
        "Other Personal\nWillingness (2025)",
    ]
    values = [
        float(np.nanmean(s["app_housing"].values[12:17])),   # Q1-25 to Q1-26 avg
        float(np.nanmean(s["app_card"].values[12:17])),
        float(np.nanmean(s["app_auto"].values[12:17])),
        float(np.nanmean(s["will_other"].values[12:17])),
    ]
    colors2 = [COLORS["positive"] if v >= 0 else COLORS["negative"] for v in values]
    bars = ax2.barh(categories, values, color=colors2, alpha=0.85, edgecolor="white")
    ax2.axvline(0, color="#2C3E50", linewidth=1.2, linestyle="--", alpha=0.7)
    ax2.set_xlabel("Average Diffusion Index (Q1/2025 – Q1/2026)")
    ax2.set_title("Average Approval/Willingness Metrics\nQ1/2025 – Q1/2026\n(Non-bank dominated segment positive → ratio ↑)")
    for bar, val in zip(bars, values):
        ax2.text(val + (1 if val >= 0 else -1), bar.get_y() + bar.get_height() / 2,
                 f"{val:+.1f}", va="center", fontsize=9, fontweight="bold",
                 ha="left" if val >= 0 else "right")

    fig.tight_layout()
    path = OUT / "fig6_approval_narrative.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# FIGURE 7 — Summary Dashboard
# ══════════════════════════════════════════════════════════════════════════════
def fig_summary_dashboard(s: dict) -> Path:
    fig = plt.figure(figsize=(16, 10))
    fig.suptitle(
        "Figure 7 — NCB PSI Shift Summary Dashboard\n"
        "Three Key PSI Changes Explained by BOT Data (2022–2026)",
        fontsize=14, fontweight="bold", y=1.01,
    )

    gs = fig.add_gridspec(2, 3, hspace=0.45, wspace=0.38)

    # ── Panel A: Bank loan balance trend ────────────────────────
    ax_a = fig.add_subplot(gs[0, 0])
    periods_hl = HL["period"]
    x6 = np.arange(len(periods_hl))
    ax_a.plot(x6, HL["commercial_bank"] / 1e6, marker="o", color=COLORS["bank_blue"],
              linewidth=2.2, markersize=7, label="Commercial Banks")
    ax_a.plot(x6, HL["credit_card_lease"] / 1e6, marker="s", color=COLORS["nonbank_red"],
              linewidth=2.2, markersize=7, label="Consumer Finance")
    ax_a.plot(x6, HL["dep_sfi"] / 1e6, marker="^", color="#2980B9",
              linewidth=2.2, markersize=7, linestyle="--", label="SFI")
    ax_a.set_xticks(x6)
    ax_a.set_xticklabels(periods_hl, rotation=35, ha="right", fontsize=7.5)
    ax_a.set_ylabel("M Baht (millions)")
    ax_a.set_title("A. Loan Balances by Institution\n(Banks ↓, SFI Stable)", fontweight="bold")
    ax_a.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v/1000:.1f}B"))
    ax_a.legend(fontsize=7)

    # ── Panel B: Credit standards — other consumer loans ────────
    ax_b = fig.add_subplot(gs[0, 1])
    vals_std = s["std_other"].values
    ax_b.bar(range(17), vals_std, color=bar_colors(pd.Series(vals_std)), alpha=0.8,
             edgecolor="white", linewidth=0.4)
    zero_line(ax_b)
    x_ticks(ax_b)
    ax_b.set_title("B. Credit Standards\n(Other Consumer Loans — Banks tight since 2022)", fontweight="bold")
    ax_b.set_ylabel("DI")

    # ── Panel C: Willingness other consumer loans ────────────────
    ax_c = fig.add_subplot(gs[0, 2])
    vals_will = s["will_other"].values
    ax_c.bar(range(17), vals_will, color=bar_colors(pd.Series(vals_will)), alpha=0.8,
             edgecolor="white", linewidth=0.4)
    zero_line(ax_c)
    x_ticks(ax_c)
    ax_c.set_title("C. Non-bank Willingness to Lend\n(Other Consumer Loans — Stays positive)", fontweight="bold")
    ax_c.set_ylabel("DI")

    # ── Panel D: Loan quality ───────────────────────────────────
    ax_d = fig.add_subplot(gs[1, 0])
    ax_d.plot(range(17), s["qual_card"].values,  marker="s", color=COLORS["credit_card"],
              linewidth=1.8, markersize=5, label="Credit Card")
    ax_d.plot(range(17), s["qual_other"].values, marker="D", color=COLORS["other"],
              linewidth=1.8, markersize=5, label="Other Consumer")
    ax_d.plot(range(17), s["qual_housing"].values, marker="o", color=COLORS["housing"],
              linewidth=1.8, markersize=5, label="Housing")
    zero_line(ax_d)
    x_ticks(ax_d)
    ax_d.set_title("D. Loan Quality Deterioration\n(Root Cause → Bank Tightening)", fontweight="bold")
    ax_d.set_ylabel("DI (< 0 = worsening)")
    ax_d.legend(fontsize=7)

    # ── Panel E: Approval ratio — auto leasing recovery ─────────
    ax_e = fig.add_subplot(gs[1, 1])
    vals_auto = s["app_auto"].values
    ax_e.bar(range(17), vals_auto, color=bar_colors(pd.Series(vals_auto)), alpha=0.8,
             edgecolor="white", linewidth=0.4)
    zero_line(ax_e)
    x_ticks(ax_e)
    ax_e.set_title("E. Auto Leasing Approval Ratio\n(Crash → Recovery drives account/enquiry ↑)", fontweight="bold")
    ax_e.set_ylabel("DI")

    # ── Panel F: Demand for other consumer loans ─────────────────
    ax_f = fig.add_subplot(gs[1, 2])
    vals_dem = s["dem_other"].values
    ax_f.bar(range(17), vals_dem, color=bar_colors(pd.Series(vals_dem)), alpha=0.8,
             edgecolor="white", linewidth=0.4)
    zero_line(ax_f)
    x_ticks(ax_f)
    ax_f.set_title("F. Demand for Other Consumer Loans\n(Persistent demand → non-bank migration ↑)", fontweight="bold")
    ax_f.set_ylabel("DI")

    fig.tight_layout()
    path = OUT / "fig7_summary_dashboard.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")
    return path


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("Loading BOT Senior Loan Officer Survey data...")
    surveys = load_survey()
    print(f"Loaded {len(surveys)} series | Quarters: {QUARTERS[0]} → {QUARTERS[-1]}")

    print("\nGenerating figures...")
    paths = {}
    paths["fig1"] = fig_household_loans(surveys)
    paths["fig2"] = fig_credit_standards(surveys)
    paths["fig3"] = fig_approval_ratio(surveys)
    paths["fig4"] = fig_demand_vs_willingness(surveys)
    paths["fig5"] = fig_loan_quality(surveys)
    paths["fig6"] = fig_approval_narrative(surveys)
    paths["fig7"] = fig_summary_dashboard(surveys)

    print(f"\nAll figures saved to: {OUT}")
    print("Files:", [p.name for p in paths.values()])
