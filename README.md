# 📊 Task 3 — Deep-Dive Analysis & Interactive Dashboarding
### ApexPlanet Software Pvt. Ltd. | 60-Day Data Analytics Internship

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Chart.js](https://img.shields.io/badge/Chart.js-Interactive-orange)
![RFM](https://img.shields.io/badge/Analysis-RFM%20Segmentation-purple)
![Status](https://img.shields.io/badge/Task-Completed-brightgreen)
![Timeline](https://img.shields.io/badge/Timeline-12%20Days-orange)

---

## 🎯 Objective
Answer complex business problems by performing a deep-dive **Customer Segmentation Analysis** using RFM scoring, defining 5 core KPIs, and building a fully interactive dashboard hosted on GitHub Pages.

---

## 🔗 Live Interactive Dashboard
### 👉 [View Dashboard](https://mohammedkaif-27.github.io/task3-deep-dive-dashboarding/interactive_dashboard.html)

---

## 📁 Repository Structure

```
task3-deep-dive-dashboarding/
│
├── cleaned_sales_data.csv       ← Input dataset (from Task 1)
├── deep_dive_analysis.py        ← RFM segmentation + chart generation
├── rfm_segments.csv             ← Output: customer RFM scores & segments
├── kpi_definitions.md           ← 5 KPIs with formulas & business rationale
├── deep_dive_report.md          ← Full written deep-dive report
├── segmentation_analysis.png    ← 5-panel segmentation chart
├── kpi_monitoring.png           ← KPI monitoring dashboard chart
├── interactive_dashboard.html   ← Interactive dashboard (GitHub Pages)
└── README.md                    ← This file
```

---

## 📌 Core KPIs Defined

| KPI | Formula | Value | Target |
|-----|---------|-------|--------|
| Average Order Value | Revenue / Orders | ₹8,314 | ₹10,000 |
| Customer Retention Rate | Repeat/Total × 100 | 3.3% | 20% |
| Revenue by Segment | Segment Rev / Total | Champions 31.8% | 50% |
| Electronics Dominance | Elec Rev / Total | 45.7% | 35–50% |
| High-Value Order Rate | Orders>10K / Total | 21.7% | 25% |

---

## 🔍 Deep-Dive: Customer Segmentation (RFM Analysis)

### Segments Identified

| Segment | Customers | Revenue | Avg Spend | Strategy |
|---------|-----------|---------|-----------|----------|
| 🏆 Champions | 10 | ₹1.59L (31.8%) | ₹15,870 | VIP rewards |
| 💚 Loyalists | 31 | ₹2.46L (49.3%) | ₹7,925 | Loyalty program |
| 🎯 Potential | 1 | ₹3,500 (0.7%) | ₹3,500 | Upsell campaigns |
| ⚠️ At-Risk | 11 | ₹36,509 (7.3%) | ₹3,319 | Re-engagement |
| 📉 Lost | 5 | ₹54,438 (10.9%) | ₹10,888 | Win-back offers |

---

## 📊 Interactive Dashboard Features

- ✅ **Live Filters** — filter by Region, Category, Payment Method, Segment
- ✅ **7 Dynamic Charts** — update instantly on filter change
- ✅ **KPI Cards** — recalculate on every filter
- ✅ **Segment Profile Table** — with revenue bars and action recommendations
- ✅ **Scatter Plot** — Recency vs Monetary colored by segment

---

## 🚀 How to Run Locally

```bash
git clone https://github.com/Mohammedkaif-27/task3-deep-dive-dashboarding.git
cd task3-deep-dive-dashboarding

pip install pandas numpy matplotlib seaborn scipy

python deep_dive_analysis.py
# Generates: segmentation_analysis.png, kpi_monitoring.png, rfm_segments.csv
```


---

## 📽️ LinkedIn Video

🎬 [Watch the 5–7 min Task 3 demo on LinkedIn](#)
*(Update after upload)*

---

## 🔗 Related Repos

- 📂 [Task 1 — Data Wrangling](https://github.com/Mohammedkaif-27/task1-data-wrangling)
- 📂 [Task 2 — EDA & Business Intelligence](https://github.com/Mohammedkaif-27/task2-eda-business-intelligence)

---

## 👨‍💻 Author
**Shaik Mohammed Kaif** | B.Tech CSE (AI & ML) | GPREC, Kurnool
Data Analytics Intern @ ApexPlanet Software Pvt. Ltd.

---
*Part of the ApexPlanet 60-Day Data Analytics Internship Program*
