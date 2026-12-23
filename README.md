<p align="center">
  <a href="https://priceiq-algorithmic-pricing.streamlit.app">
    <img src="https://img.shields.io/badge/Live_Dashboard-Launch_PriceIQ-10B981?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Dashboard">
  </a>
</p>


<div align="center">

# PriceIQ | Algorithmic Pricing Intelligence

### Causal Inference & Synthetic Control Engine for Algorithmic Pricing

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)

**Zaalima Development | Data Analytics Internship**

**Group 12 | Project 01**

</div>

---

## Project Overview

PriceIQ is an interactive pricing intelligence platform designed to analyze revenue performance, evaluate algorithmic pricing interventions, estimate counterfactual outcomes, and support data-driven pricing decisions.

The project integrates data analytics, causal inference, Double Machine Learning, Synthetic Control, statistical validation, and interactive business intelligence dashboards.

## Business Objectives

- Analyze pricing, sales, and revenue performance.
- Evaluate the impact of algorithmic pricing interventions.
- Estimate counterfactual revenue without the intervention.
- Identify market-level treatment effect heterogeneity.
- Perform statistical validation and sensitivity analysis.
- Simulate alternative pricing strategies.
- Generate actionable business recommendations.

## Dataset Overview

| Attribute | Description |
|---|---|
| Total Records | 116,960 |
| Total Features | 18 |
| Regional Markets | 20 |
| Treated Markets | 4 |
| Control Markets | 16 |
| Intervention Date | July 1, 2025 |
| Dataset Format | Excel |
| Model Output Formats | CSV and Excel |

The treated market cohort consists of Delhi, Mumbai, Lucknow, and Pune.

The dataset includes transaction information, product prices, units sold, revenue, competitor prices, marketing expenditure, discount percentages, and treatment indicators.

Dataset provenance should be independently verified before interpreting the findings as real-world commercial evidence.

## System Architecture

```mermaid
flowchart TD
    A[Raw Pricing Dataset] --> B[Data Cleaning and EDA]
    B --> C[Cleaned Dataset]
    C --> D[Causal Inference and DML]
    C --> E[Synthetic Control Model]
    D --> F[Causal Model Outputs]
    E --> G[Counterfactual Results]
    C --> H[PriceIQ Dashboard]
    F --> H
    G --> H
    H --> I[Pricing Simulator]
    H --> J[Model Validation]
    H --> K[Executive Report]
```

## Dashboard Modules

### 1. Overview

- Interactive market and product filters
- Date range selection
- Revenue and sales KPIs
- Average selling price
- Estimated revenue impact
- Revenue trend analysis
- Product and market performance
- Data quality monitoring

### 2. Dataset Exploration

- Dataset dimensions
- Market coverage
- Interactive data preview
- Missing value analysis
- Dataset quality assessment

### 3. Causal Analysis

- Difference-in-Differences analysis
- Double Machine Learning estimates
- Causal Directed Acyclic Graph
- Parallel trends diagnostics
- Propensity score overlap
- Conditional Average Treatment Effects
- Market-level treatment effect analysis
- Model validation and CSV exports

### 4. Synthetic Control

- Actual versus counterfactual revenue
- Daily estimated revenue impact
- Donor market weight analysis
- Leave-One-Out sensitivity analysis
- Placebo testing
- MSPE and RMSE evaluation
- Downloadable model results

### 5. Pricing Simulator

- Market and product selection
- Interactive price adjustment
- Configurable demand elasticity
- Estimated sales and revenue
- Pricing scenario comparison
- Best tested revenue scenario
- Downloadable simulation reports

The simulator uses hypothetical demand elasticity assumptions and does not represent a validated causal pricing forecast.

### 6. Model Validation

- Cross-model comparison
- Statistical significance analysis
- Model reliability assessment
- Identification limitations
- Business decision readiness
- Downloadable validation reports

### 7. Executive Report

- Executive summary
- Business performance indicators
- Market and product insights
- Revenue impact analysis
- Strategic recommendations
- Project limitations and future scope
- Downloadable executive reports

## Causal Inference Methodology

The causal inference module evaluates pricing intervention effects using:

- Difference-in-Differences (DiD)
- Log Revenue DiD
- Double Machine Learning (DML)
- Market-level cross-fitting
- Conditional Average Treatment Effects (CATE)
- Propensity score overlap diagnostics
- Placebo intervention testing

### Model Results

| Model | Estimated Effect | Interpretation |
|---|---:|---|
| Revenue DiD | -20,657.34 INR | Parallel trends concern |
| Log Revenue DiD | -0.04679 log units | Robustness estimate |
| Original Linear DML | +148,777.33 INR | Identification concerns |
| Revised Market-Level DML | -129,185.97 INR | Invalid statistical inference |
| Placebo DiD | -6,268.53 INR | Significant placebo effect |
| Overlap-Restricted DiD | -38,712.09 INR | Rank-deficient sample |

The models use different estimation approaches and should not be treated as directly interchangeable.

The significant placebo effect, limited propensity overlap, and covariance warnings restrict the strength of causal conclusions.

## Synthetic Control Methodology

The Synthetic Control Method constructs a weighted combination of untreated donor markets to estimate the revenue trajectory of the treated market cohort in the absence of the pricing intervention.

The methodology includes:

1. Treated and control market identification.
2. Nonnegative donor weight optimization using SLSQP.
3. Pre-intervention prediction error minimization.
4. Post-intervention counterfactual estimation.
5. In-space placebo testing.
6. Leave-One-Out sensitivity analysis.

### Synthetic Control Results

| Metric | Estimated Value |
|---|---:|
| Average Daily Actual Revenue | INR 528,108.01 |
| Average Daily Counterfactual Revenue | INR 553,321.87 |
| Average Daily Revenue Impact | INR -25,213.87 |
| Estimated Revenue Lift | -4.56% |
| Pre-Intervention RMSE | 18,740.67 |
| Post/Pre MSPE Ratio | 3.24 |
| Placebo Rank | 1 / 17 |
| Placebo P-Value | 0.059 |
| Leave-One-Out Impact | INR -25,810.08 |

These estimates represent the average treated market cohort rather than the combined revenue of all treated markets.

The estimated revenue decline is not statistically significant at the conventional 5% significance level. It should not be interpreted as a confirmed causal effect.

Detailed evaluation notes are available in:

[Model Evaluation Notes](outputs/evaluation_notes.md)

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Statistical Analysis | Statsmodels |
| Machine Learning | Scikit-learn, EconML |
| Optimization | SciPy |
| Dashboard | Streamlit |
| Visualization | Plotly, Matplotlib, Seaborn |
| Data Files | Excel, CSV, OpenPyXL |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## Repository Structure

```text
Algorithmic-pricing-group12/
|
|-- .streamlit/
|   `-- config.toml
|
|-- dashboard/
|   `-- app.py
|
|-- data/
|   |-- Raw_Algorithmic_Pricing_Dataset.xlsx
|   |-- Cleaned_Algorithmic_Pricing_Dataset.xlsx
|   `-- README.md
|
|-- causal_inference/
|   |-- Algorithmic_Pricing_Analysis.ipynb
|   `-- outputs/
|       |-- Causal analysis visualizations
|       `-- Statistical model Excel results
|
|-- models/
|   `-- synthetic_control.py
|
|-- outputs/
|   |-- synthetic_results.csv
|   `-- evaluation_notes.md
|
|-- inspect_dataset.py/
|-- Algorithmic_Pricing_Analysis.ipynb
|-- final_dataset.xlsx
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Installation and Setup

### 1. Clone the Dashboard Branch

```bash
git clone -b dashboard https://github.com/Ritesh767says/Algorithmic-pricing-group12.git
cd Algorithmic-pricing-group12
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dashboard Dependencies

```bash
python -m pip install -r requirements.txt
```

The dashboard consumes existing model outputs. Reproducing the original statistical models requires additional dependencies.

### 4. Run the Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the following URL in your browser:

http://localhost:8501

## Reproducing the Synthetic Control Model

Install the model dependencies in a compatible Python environment:

```bash
python -m pip install -r requirements-models.txt
```

Run the model pipeline:

```bash
python models/synthetic_control.py
```

This pipeline generates the synthetic control results and evaluation notes. Back up existing outputs before regenerating them.

## Data Quality and Error Handling

The dashboard includes:

- Dataset file existence checks
- Required column validation
- Empty dataset detection
- Numeric and date validation
- Missing model file detection
- Causal output schema validation
- Synthetic control result validation
- Empty filter handling
- Missing value-aware KPI aggregation
- User-friendly error messages

## Team Members and Responsibilities

| Team Member | Responsibility |
|---|---|
| Sailada Darshan | Team Leader, Data Cleaning and EDA |
| MD Sameer | Causal Inference and Double Machine Learning |
| Nimmathota Pranay | Synthetic Control and Model Evaluation |
| Ritesh | Dashboard Development, Model Integration and Executive Reporting |

## Development Workflow

The project uses separate Git branches for collaborative development:

- `main`
- `data-cleaning`
- `causal-inference`
- `synthetic-control`
- `sameer-casual-outputs`
- `dashboard`

The dashboard branch integrates the cleaned dataset, causal inference outputs, synthetic control results, and business intelligence modules.

## Project Limitations

- Limited number of treated markets.
- Potential violations of parallel trends assumptions.
- Limited propensity score overlap.
- Conflicting DML effect estimates.
- Statistical inference limitations.
- Hypothetical demand elasticity assumptions.
- Dataset provenance requires independent verification.

## Future Scope

- Improved causal identification strategies.
- Controlled pricing experiments.
- Empirical demand elasticity estimation.
- Profit and cost optimization.
- Automated model retraining.
- Real-time data integration.
- Cloud dashboard deployment.
- Automated regression testing.

## Project Status

- [x] Data Cleaning and EDA
- [x] Causal Inference and DML Integration
- [x] Synthetic Control Integration
- [x] Interactive Dashboard Development
- [x] Pricing Simulator
- [x] Model Validation
- [x] Executive Reporting
- [x] Professional Dashboard UI
- [x] Error Handling Implementation
- [ ] Comprehensive Regression Testing
- [ ] Deployment Verification

---

<div align="center">

### PriceIQ

**Transforming Pricing Data into Actionable Business Intelligence**

Developed by Group 12

Zaalima Development - Data Analytics Internship

</div>
