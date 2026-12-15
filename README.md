
# Algorithmic Pricing Causal Inference — Synthetic Control Analysis

This repository evaluates the causal revenue impact of an algorithmic pricing rollout (effective **July 1, 2025**) across Indian regional markets using the **Synthetic Control Method (SCM)**.

---

## Project Overview & Methodology

To isolate the true causal impact of algorithmic pricing from seasonal trends and market-wide shocks, we construct a **Synthetic Control** counterfactual baseline from unaffected donor markets:

1. **Donor Pool Selection:** Separated treated market(s) from unaffected control cities (`Treated_Market == 0`).
2. **Constrained Weight Optimization:** Solved for nonnegative donor weights (\(w_j \ge 0\), \(\sum w_j = 1\)) via Sequential Least Squares Programming (`SLSQP`) on normalized pre-intervention daily revenue (`< 2025-07-01`) to minimize Pre-Treatment Mean Squared Prediction Error (MSPE).
3. **Counterfactual Estimation:** Projected synthetic daily revenue into the post-intervention period to measure daily and average revenue lift (`Actual_Revenue - Counterfactual_Revenue`).
4. **Validation & Robustness Checks:**
   - **In-Space Placebo Tests:** Re-estimated synthetic controls for every unaffected donor city to compute empirical Post/Pre MSPE ratios and permutation p-values.
   - **Leave-One-Out (LOO) Sensitivity Analysis:** Dropped the highest-weighted donor market (**Bengaluru**) to verify that treatment effect estimates are not driven by a single control city.

---

## Key Findings (Member 3 Evaluation Summary)

- **Estimated Causal Effect:** Post-intervention algorithmic pricing resulted in an average daily revenue change of **-25,233.87** compared to the synthetic counterfactual.
- **Leave-One-Out Sensitivity:** Excluding the top donor (**Bengaluru**) yields an average post-intervention revenue change of **-25,830.60**, confirming high stability across donor compositions.
- **Placebo Diagnostics:** Donor placebo Post/Pre MSPE ratios cluster between **1.09 and 1.28** (top placebo cities: Bhopal, Hyderabad, Indore, Nagpur, Agra), providing a clear benchmark for statistical inference. *(Full donor weights and MSPE metrics are available in `outputs/evaluation_notes.md`.)*

---

## Repository Structure

```text
├── Algorithmic_Pricing_Analysis.ipynb   # Exploratory analysis & Causal DAG visualization
├── final_dataset.xlsx                   # Multi-market transaction & revenue dataset
├── inspect_dataset.py                   # Dataset inspection helper script
├── models/
│   └── synthetic_control.py             # SCM optimization, placebo tests & LOO sensitivity script
├── outputs/
│   ├── synthetic_results.csv            # Time-series counterfactuals & placebo effects (for Streamlit dashboard)
│   └── evaluation_notes.md              # Detailed MSPE, donor weights, and validation notes
└── requirements.txt                     # Python dependencies
```

---

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd synthetic-control
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install scipy openpyxl
   ```

3. **Run the Synthetic Control pipeline:**
   ```bash
   python models/synthetic_control.py
   ```
   This regenerates `outputs/synthetic_results.csv` and `outputs/evaluation_notes.md`.
# Algorithmic Pricing - Group 12

## Project Title
Causal Inference & Synthetic Control Engine for Algorithmic Pricing

## Project Objective
To analyze the impact of pricing changes on sales and revenue.

## Team Members

- Sailada Darshan - Team Leader
- Ritesh 
- MD Sameer 
- Nimmathota Pranay
  
## Project Modules
- Data Cleaning and EDA
- Causal Inference and Double Machine Learning
- Synthetic Control Method
- Interactive Dashboard Development

## Technologies
Python, Pandas, NumPy, DoWhy, EconML, SciPy, Streamlit

## Project Status
Development in Progress

