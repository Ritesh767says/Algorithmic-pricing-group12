# Member 3 — Synthetic Control & Evaluation Notes

## 1. Setup & Donor Pool Selection
- **Treated Unit:** Treated_Cohort_Avg (Delhi, Mumbai, Lucknow, Pune)
- **Donor Pool:** 16 unaffected control markets (Jaipur, Patna, Bhopal, Indore, Surat, Nagpur, Kanpur, Agra, Kolkata, Chennai, Hyderabad, Bengaluru, Kochi, Ranchi, Chandigarh, Ahmedabad)
- **Intervention Date:** 2025-07-01
- **Optimization:** Nonnegative weights ($w_j \ge 0$) constrained to $\sum w_j = 1$ minimizing pre-treatment MSPE.

## 2. Optimal Donor Weights (> 0.1%)
- **Bengaluru:** 0.2231 (22.3%)
- **Ranchi:** 0.1937 (19.4%)
- **Chennai:** 0.1320 (13.2%)
- **Surat:** 0.1236 (12.4%)
- **Kochi:** 0.0751 (7.5%)
- **Chandigarh:** 0.0588 (5.9%)
- **Nagpur:** 0.0510 (5.1%)
- **Hyderabad:** 0.0506 (5.1%)
- **Ahmedabad:** 0.0354 (3.5%)
- **Indore:** 0.0261 (2.6%)
- **Kolkata:** 0.0248 (2.5%)
- **Patna:** 0.0039 (0.4%)
- **Jaipur:** 0.0017 (0.2%)

## 3. Pre-Treatment Fit & Causal Effect Estimate
- **Pre-Treatment MSPE:** 351,212,703.32 (RMSE: 18,740.67)
- **Post-Treatment MSPE:** 1,137,486,802.79
- **Average Post-Intervention Daily Revenue Lift:** -25,213.87 (-4.56%)

## 4. Placebo & Sensitivity Validation
- **In-Space Placebo Test:** Treated Post/Pre MSPE Ratio = **3.24**, ranking **1 of 17** markets (empirical permutation p-value = **0.059**).
- **Top 5 Donor Placebo Post/Pre MSPE Ratios:**
- **Bhopal:** 1.26
- **Hyderabad:** 1.24
- **Indore:** 1.16
- **Nagpur:** 1.15
- **Agra:** 1.09
- **Leave-One-Out (LOO) Sensitivity Check:** Dropping top donor (**Bengaluru**) yields an average post-intervention lift of **-25,810.08** (vs. baseline **-25,213.87**), confirming results are not driven by a single control market.

## 5. Handoff Artifacts for Member 4 (Dashboard)
- `models/synthetic_control.py`
- `outputs/synthetic_results.csv`
