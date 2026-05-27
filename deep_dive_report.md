# 📊 Deep-Dive Analysis Report — Customer Segmentation
### ApexPlanet Internship | Task 3: Deep-Dive Analysis & Interactive Dashboarding
**Author:** Shaik Mohammed Kaif | **Method:** RFM Segmentation Analysis

---

## 1. Objective
Perform a deep-dive Customer Segmentation Analysis using RFM (Recency, Frequency, Monetary) scoring to identify distinct customer groups, understand their behavior, and propose targeted business strategies for each segment.

---

## 2. Methodology — RFM Scoring

| Dimension | Definition | Scoring |
|-----------|-----------|---------|
| **Recency (R)** | Days since last purchase (lower = better) | 1–3 (3 = most recent) |
| **Frequency (F)** | Number of orders placed | 1–3 (3 = most frequent) |
| **Monetary (M)** | Total spend (higher = better) | 1–3 (3 = highest spender) |
| **RFM Score** | R + F + M combined | 3–9 |

**Segmentation Rules:**
- **Champions** (Score ≥ 8): Best customers — recent, frequent, high spend
- **Loyalists** (Score ≥ 6 or Frequency ≥ 2): Regular buyers with decent spend
- **Potential** (R ≥ 2, Score ≥ 5): Recent buyers who could become loyalists
- **At-Risk** (R ≤ 1, Score ≤ 4): Haven't bought recently, low engagement
- **Lost** (Remaining): Inactive, low-value customers

---

## 3. Segment Results

| Segment | Customers | Total Revenue | Avg Spend | Avg Recency | Revenue Share |
|---------|-----------|--------------|-----------|-------------|---------------|
| **Champions** | 10 | ₹1,58,695 | ₹15,870 | 51 days | 31.8% |
| **Loyalists** | 31 | ₹2,45,690 | ₹7,925 | 83 days | 49.3% |
| **Potential** | 1 | ₹3,500 | ₹3,500 | 119 days | 0.7% |
| **At-Risk** | 11 | ₹36,509 | ₹3,319 | 150 days | 7.3% |
| **Lost** | 5 | ₹54,438 | ₹10,888 | 146 days | 10.9% |

---

## 4. Segment Deep-Dive

### 🏆 Champions (10 customers, 31.8% revenue)
- Avg spend of ₹15,870 — nearly 2× the overall average
- Most recent buyers (51 days avg recency)
- Include top products: Laptop Pro 15, Sofa Set, Air Conditioner, Washing Machine, Refrigerator
- **Dominated by Credit Card payments** and North/South regions
- **Strategy:** VIP loyalty tier, early access to new products, exclusive bundles

### 💚 Loyalists (31 customers, 49.3% revenue)
- Largest segment — backbone of the business
- Avg spend ₹7,925 — slightly below overall avg ₹8,314
- Mixed payment methods; present in all regions
- **Strategy:** Loyalty points program, referral incentives, subscription offers

### 🎯 Potential (1 customer, 0.7% revenue)
- Small but growing segment — recent buyer, mid-range spend
- **Strategy:** Targeted upsell campaign, personalized recommendations

### ⚠️ At-Risk (11 customers, 7.3% revenue)
- 150 days since last purchase — dangerous drop-off
- Low avg spend (₹3,319)
- **Strategy:** Re-engagement email with 15% discount, limited-time offer

### 📉 Lost (5 customers, 10.9% revenue)
- Paradox: High avg spend (₹10,888) but not returning
- These are likely one-time big-ticket buyers (furniture, sports equipment)
- **Strategy:** Win-back campaign, survey to understand why they didn't return

---

## 5. Cohort Analysis

| Cohort (First Order Month) | Customers | Month 1 Retention |
|---------------------------|-----------|-------------------|
| January 2024 | 9 | 11.1% (1 returned) |
| February 2024 | 9 | 0% |
| March 2024 | 11 | 0% |
| April 2024 | 13 | 0% |
| May 2024 | 12 | 0% |
| June 2024 | 6 | 0% (too recent) |

**Key Finding:** Only 1 customer (Rahul Sharma, C101) made a repeat purchase in the dataset period. Jan cohort has 11.1% retention — all other cohorts 0%. This confirms the critical retention gap.

---

## 6. Key Insights

1. **Top 10 Champions generate ₹1.58L (31.8%)** from just 16.7% of customers — classic Pareto principle
2. **31 Loyalists generate 49.3% of revenue** — the real engine of the business
3. **11 At-Risk customers** represent ₹36,509 of recoverable revenue through re-engagement
4. **Lost segment paradox:** 5 customers with high avg spend (₹10,888) who never came back — high-value win-back target
5. **Overall retention rate: 3.3%** — acquiring customers is happening but retaining is failing

---

## 7. Business Recommendations

| Priority | Action | Target Segment | Expected Impact |
|----------|--------|----------------|----------------|
| 🔴 Critical | Launch loyalty program (points + tiers) | All | +15% retention |
| 🔴 Critical | Win-back campaign with exclusive deals | Lost + At-Risk | Recover ₹90K revenue |
| 🟡 High | VIP tier with early access & free shipping | Champions | Increase AOV to ₹20K+ |
| 🟡 High | Referral program (₹500 cashback per referral) | Loyalists | Grow customer base |
| 🟢 Medium | Personalized product recommendations | Potential | Convert to Loyalists |

---

## 8. Dashboard
🔗 **Live Interactive Dashboard:** [View on GitHub Pages](https://mohammedkaif-27.github.io/task3-deep-dive-dashboarding/interactive_dashboard.html)


---

*Task 3 — Deep-Dive Analysis & Interactive Dashboarding | ApexPlanet 60-Day Internship*
