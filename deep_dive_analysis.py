"""
=============================================================
 ApexPlanet Internship - Task 3: Deep-Dive Analysis
 Author  : Shaik Mohammed Kaif
 Analysis: Customer Segmentation (RFM-based Business Rules)
 Charts  : Segmentation + Cohort-style + KPI Visuals
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings("ignore")

# ── Style
plt.rcParams.update({
    "figure.facecolor": "#0f0f1a", "axes.facecolor": "#1a1a2e",
    "axes.edgecolor": "#444466",   "axes.labelcolor": "#e0e0ff",
    "xtick.color":    "#aaaacc",   "ytick.color":    "#aaaacc",
    "text.color":     "#e0e0ff",   "grid.color":     "#2a2a4a",
    "grid.linestyle": "--",        "grid.alpha":     0.5,
})
COLORS = {"Champions": "#7c6af7", "Loyalists": "#00d4aa",
          "Potential":  "#ffd166", "At-Risk":   "#ff6b9d",
          "Lost":       "#ef476f"}
PAL = list(COLORS.values())

# ─────────────────────────────────────────────
# LOAD
# ─────────────────────────────────────────────
df = pd.read_csv("cleaned_sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
SNAPSHOT = pd.Timestamp("2024-06-30")
print(f"Loaded: {df.shape[0]} rows\n")


# =============================================================
# STEP 1 — RFM CALCULATION
# =============================================================
print("=" * 60)
print("STEP 1: RFM Analysis")
print("=" * 60)

rfm = df.groupby("customer_id").agg(
    Recency   = ("order_date",   lambda x: (SNAPSHOT - x.max()).days),
    Frequency = ("order_id",     "count"),
    Monetary  = ("total_amount", "sum"),
    Customer_Name = ("customer_name", "first"),
    Region    = ("region",       "first"),
    Category  = ("category",     lambda x: x.mode()[0]),
    Payment   = ("payment_method","first"),
).reset_index()

# Score each dimension 1-3
rfm["R_Score"] = pd.cut(rfm["Recency"],   bins=3, labels=[3,2,1]).astype(int)
rfm["F_Score"] = pd.cut(rfm["Frequency"].rank(method="first"), bins=3, labels=[1,2,3]).astype(int)
rfm["M_Score"] = pd.cut(rfm["Monetary"].rank(method="first"),  bins=3, labels=[1,2,3]).astype(int)
rfm["RFM_Score"] = rfm["R_Score"] + rfm["F_Score"] + rfm["M_Score"]


# =============================================================
# STEP 2 — SEGMENTATION (Business Rules)
# =============================================================
print("\n" + "=" * 60)
print("STEP 2: Customer Segmentation")
print("=" * 60)

def segment(row):
    r, f, m = row["R_Score"], row["F_Score"], row["M_Score"]
    score   = row["RFM_Score"]
    if score >= 8:                    return "Champions"
    elif f >= 2 or score >= 6:        return "Loyalists"
    elif r >= 2 and score >= 5:       return "Potential"
    elif r <= 1 and score <= 4:       return "At-Risk"
    else:                             return "Lost"

rfm["Segment"] = rfm.apply(segment, axis=1)

seg_summary = rfm.groupby("Segment").agg(
    Customers = ("customer_id","count"),
    Total_Revenue = ("Monetary","sum"),
    Avg_Spend  = ("Monetary","mean"),
    Avg_Recency = ("Recency","mean"),
    Avg_Frequency = ("Frequency","mean"),
).round(2)
seg_summary["Revenue_Share%"] = (seg_summary["Total_Revenue"] / seg_summary["Total_Revenue"].sum() * 100).round(1)

print(seg_summary.to_string())
rfm.to_csv("rfm_segments.csv", index=False)
print("\nSaved: rfm_segments.csv")


# =============================================================
# STEP 3 — MONTHLY COHORT ANALYSIS (Retention)
# =============================================================
print("\n" + "=" * 60)
print("STEP 3: Cohort Analysis")
print("=" * 60)

df["cohort_month"] = df.groupby("customer_id")["order_date"].transform("min").dt.to_period("M")
df["order_month_period"] = df["order_date"].dt.to_period("M")
df["cohort_index"] = (df["order_month_period"] - df["cohort_month"]).apply(lambda x: x.n)

cohort_data = df.groupby(["cohort_month","cohort_index"])["customer_id"].nunique().reset_index()
cohort_pivot = cohort_data.pivot(index="cohort_month", columns="cohort_index", values="customer_id").fillna(0)
cohort_size  = cohort_pivot.iloc[:, 0]
cohort_pct   = cohort_pivot.divide(cohort_size, axis=0).round(3) * 100

print("\nCohort Retention (%):")
print(cohort_pct.to_string())


# =============================================================
# STEP 4 — CHARTS
# =============================================================
print("\n" + "=" * 60)
print("STEP 4: Generating Charts")
print("=" * 60)

# ── CHART 1: Segmentation Deep-Dive (4-panel)
fig = plt.figure(figsize=(18, 13))
fig.patch.set_facecolor("#0f0f1a")
fig.suptitle("Customer Segmentation Deep-Dive Analysis", fontsize=20,
             color="#7c6af7", fontweight="bold", y=0.98)

gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.42, wspace=0.35)

# Panel 1: Segment Count (donut)
ax1 = fig.add_subplot(gs[0, 0])
seg_counts = rfm["Segment"].value_counts()
colors_seg = [COLORS.get(s, "#888") for s in seg_counts.index]
wedges, texts, autotexts = ax1.pie(
    seg_counts.values, labels=seg_counts.index, autopct="%1.0f%%",
    colors=colors_seg, startangle=90, wedgeprops=dict(width=0.55),
    pctdistance=0.78
)
for t in texts + autotexts:
    t.set_color("#e0e0ff"); t.set_fontsize(9)
ax1.set_title("Customer Segments\n(by Count)", color="#e0e0ff", fontsize=11)

# Panel 2: Revenue per Segment (bar)
ax2 = fig.add_subplot(gs[0, 1])
seg_rev = rfm.groupby("Segment")["Monetary"].sum().sort_values(ascending=False)
colors2 = [COLORS.get(s, "#888") for s in seg_rev.index]
bars = ax2.bar(seg_rev.index, seg_rev.values, color=colors2, edgecolor="#0f0f1a", width=0.55)
ax2.set_title("Revenue by Segment (₹)", color="#e0e0ff", fontsize=11)
ax2.set_xlabel("Segment"); ax2.set_ylabel("Total Revenue (₹)")
ax2.tick_params(axis="x", rotation=25)
ax2.grid(True, axis="y")
for bar, val in zip(bars, seg_rev.values):
    ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+500,
             f"₹{val/1000:.0f}K", ha="center", fontsize=8, color="#ffd166")

# Panel 3: Avg Spend per Segment
ax3 = fig.add_subplot(gs[0, 2])
seg_avg = rfm.groupby("Segment")["Monetary"].mean().sort_values(ascending=False)
colors3 = [COLORS.get(s, "#888") for s in seg_avg.index]
bars3 = ax3.barh(seg_avg.index, seg_avg.values, color=colors3, edgecolor="#0f0f1a")
ax3.set_title("Avg Spend per Customer (₹)", color="#e0e0ff", fontsize=11)
ax3.set_xlabel("Avg Monetary Value (₹)")
ax3.grid(True, axis="x")
for bar, val in zip(bars3, seg_avg.values):
    ax3.text(bar.get_width()+200, bar.get_y()+bar.get_height()/2,
             f"₹{val:,.0f}", va="center", fontsize=9, color="#ffd166")

# Panel 4: Recency vs Monetary scatter (segmented)
ax4 = fig.add_subplot(gs[1, 0:2])
for seg, grp in rfm.groupby("Segment"):
    ax4.scatter(grp["Recency"], grp["Monetary"], label=seg,
                color=COLORS.get(seg, "#888"), s=100, alpha=0.8,
                edgecolors="#0f0f1a", linewidth=0.5)
ax4.set_title("Recency vs Monetary Value by Segment", color="#e0e0ff", fontsize=11)
ax4.set_xlabel("Recency (Days since last order)")
ax4.set_ylabel("Total Spend (₹)")
ax4.legend(fontsize=9)
ax4.grid(True)

# Panel 5: Segment × Category heatmap
ax5 = fig.add_subplot(gs[1, 2])
seg_cat = df.merge(rfm[["customer_id","Segment"]], on="customer_id")
hm_data = seg_cat.groupby(["Segment","category"])["total_amount"].sum().unstack(fill_value=0)
top_cats = hm_data.sum().sort_values(ascending=False).head(5).index
hm_data = hm_data[top_cats]
sns.heatmap(hm_data, annot=True, fmt=".0f", cmap="YlOrRd", ax=ax5,
            linewidths=0.5, linecolor="#0f0f1a", annot_kws={"size": 8})
ax5.set_title("Segment × Category Revenue (₹)", color="#e0e0ff", fontsize=11)
ax5.tick_params(colors="#e0e0ff", rotation=30)

plt.savefig("segmentation_analysis.png", dpi=150, bbox_inches="tight", facecolor="#0f0f1a")
plt.close()
print("Saved: segmentation_analysis.png")


# ── CHART 2: KPI Dashboard Visual
fig2, axes2 = plt.subplots(2, 3, figsize=(18, 10))
fig2.patch.set_facecolor("#0f0f1a")
fig2.suptitle("Core KPI Monitoring Dashboard", fontsize=18,
              color="#7c6af7", fontweight="bold")

# KPI 1: AOV gauge-style
ax = axes2[0, 0]
current_aov = df["total_amount"].mean()
target_aov  = 10000
pct = min(current_aov / target_aov, 1.0)
theta = np.linspace(np.pi, 0, 100)
ax.plot(np.cos(theta), np.sin(theta), color="#2a2a4a", linewidth=15, solid_capstyle="round")
theta_fill = np.linspace(np.pi, np.pi - np.pi * pct, 100)
ax.plot(np.cos(theta_fill), np.sin(theta_fill), color="#7c6af7", linewidth=15, solid_capstyle="round")
ax.text(0, 0.15, f"₹{current_aov:,.0f}", ha="center", fontsize=18, fontweight="bold", color="#7c6af7")
ax.text(0, -0.2, f"Target: ₹{target_aov:,}", ha="center", fontsize=10, color="#aaaacc")
ax.text(0, -0.45, "Avg Order Value", ha="center", fontsize=11, color="#e0e0ff", fontweight="bold")
ax.set_xlim(-1.3, 1.3); ax.set_ylim(-0.7, 1.2)
ax.axis("off"); ax.set_facecolor("#1a1a2e")
ax.set_title("KPI 1: AOV", color="#e0e0ff", fontsize=11)

# KPI 2: Retention Rate
ax = axes2[0, 1]
retention = rfm[rfm["Frequency"] > 1].shape[0] / rfm.shape[0] * 100
sizes = [retention, 100 - retention]
ax.pie(sizes, colors=["#00d4aa", "#2a2a4a"], startangle=90,
       wedgeprops=dict(width=0.55), counterclock=False)
ax.text(0, 0.1, f"{retention:.1f}%", ha="center", fontsize=20, fontweight="bold", color="#00d4aa")
ax.text(0, -0.25, "Retention Rate", ha="center", fontsize=10, color="#e0e0ff")
ax.text(0, -0.55, "Target: 20%", ha="center", fontsize=9, color="#ff6b9d")
ax.set_title("KPI 2: Customer Retention", color="#e0e0ff", fontsize=11)

# KPI 3: Segment Revenue Share
ax = axes2[0, 2]
seg_rev2 = rfm.groupby("Segment")["Monetary"].sum()
colors_s = [COLORS.get(s, "#888") for s in seg_rev2.index]
wedges, texts, autotexts = ax.pie(
    seg_rev2.values, labels=seg_rev2.index, autopct="%1.1f%%",
    colors=colors_s, startangle=90, wedgeprops=dict(width=0.55), pctdistance=0.78
)
for t in texts + autotexts:
    t.set_color("#e0e0ff"); t.set_fontsize(8)
ax.set_title("KPI 3: Revenue by Segment", color="#e0e0ff", fontsize=11)

# KPI 4: Electronics Dominance
ax = axes2[1, 0]
cat_rev2 = df.groupby("category")["total_amount"].sum().sort_values(ascending=False)
colors_c = ["#7c6af7" if c == "Electronics" else "#2a2a4a" for c in cat_rev2.index]
bars = ax.bar(cat_rev2.index, cat_rev2.values, color=colors_c, edgecolor="#0f0f1a")
ax.set_title("KPI 4: Electronics Dominance", color="#e0e0ff", fontsize=11)
ax.set_xlabel("Category"); ax.set_ylabel("Revenue (₹)")
ax.tick_params(axis="x", rotation=40)
ax.grid(True, axis="y")
elec_pct = cat_rev2["Electronics"] / cat_rev2.sum() * 100
ax.text(0, cat_rev2.max() * 0.92, f"Electronics = {elec_pct:.1f}%",
        fontsize=10, color="#ffd166", fontweight="bold")

# KPI 5: High-Value Order Rate
ax = axes2[1, 1]
hv = df[df["total_amount"] > 10000]["total_amount"].sum()
lv = df[df["total_amount"] <= 10000]["total_amount"].sum()
ax.pie([hv, lv], labels=["High-Value\n(>₹10K)", "Standard\n(≤₹10K)"],
       autopct="%1.1f%%", colors=["#7c6af7", "#2a2a4a"],
       startangle=90, wedgeprops=dict(width=0.55), pctdistance=0.78)
ax.set_title("KPI 5: High-Value Order Rate", color="#e0e0ff", fontsize=11)
for text in ax.texts:
    text.set_color("#e0e0ff"); text.set_fontsize(9)

# KPI Summary table
ax = axes2[1, 2]
ax.axis("off")
kpi_table = [
    ["KPI", "Current", "Target", "Status"],
    ["AOV", "₹8,314", "₹10,000", "🟡 Near"],
    ["Retention", "3.3%", "20%", "🔴 Low"],
    ["Champion Rev", "43.7%", "50%", "🟡 Growing"],
    ["Electronics", "45.7%", "35-50%", "🟢 Healthy"],
    ["HV Order Rate", "21.7%", "25%", "🟡 Near"],
]
tbl = ax.table(cellText=kpi_table[1:], colLabels=kpi_table[0],
               cellLoc="center", loc="center",
               colWidths=[0.35, 0.22, 0.22, 0.21])
tbl.auto_set_font_size(False)
tbl.set_fontsize(10)
for (r, c), cell in tbl.get_celld().items():
    cell.set_facecolor("#1a1a2e" if r % 2 == 0 else "#14142a")
    cell.set_edgecolor("#2a2a4a")
    cell.set_text_props(color="#e0e0ff")
    if r == 0:
        cell.set_facecolor("#7c6af7")
        cell.set_text_props(color="white", fontweight="bold")
ax.set_title("KPI Summary", color="#e0e0ff", fontsize=11)

plt.tight_layout(pad=2.5)
plt.savefig("kpi_monitoring.png", dpi=150, bbox_inches="tight", facecolor="#0f0f1a")
plt.close()
print("Saved: kpi_monitoring.png")


# =============================================================
# STEP 5 — PRINT SEGMENT PROFILES
# =============================================================
print("\n" + "=" * 60)
print("STEP 5: Segment Profiles")
print("=" * 60)

for seg in ["Champions", "Loyalists", "Potential", "At-Risk", "Lost"]:
    grp = rfm[rfm["Segment"] == seg]
    if len(grp) == 0:
        continue
    print(f"\n{'─'*50}")
    print(f"  {seg.upper()} ({len(grp)} customers)")
    print(f"  Avg Spend    : ₹{grp['Monetary'].mean():,.0f}")
    print(f"  Avg Recency  : {grp['Recency'].mean():.0f} days ago")
    print(f"  Avg Frequency: {grp['Frequency'].mean():.1f} orders")
    print(f"  Total Revenue: ₹{grp['Monetary'].sum():,.0f}")
    print(f"  Revenue Share: {grp['Monetary'].sum()/rfm['Monetary'].sum()*100:.1f}%")

print("\n✅ Task 3 Deep-Dive Complete!")
