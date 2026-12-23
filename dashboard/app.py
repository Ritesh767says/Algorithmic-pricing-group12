
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.io as pio
import plotly.graph_objects as go
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="PriceIQ | Pricing Analytics",
    page_icon="📊",
    layout="wide"
)
# PriceIQ professional dashboard styling
st.markdown("""
<style>

    /* Main dashboard spacing */
   .block-container {
    padding-top: 5rem !important;
    padding-bottom: 3rem;
    max-width: 1600px;
}
    }

    /* Modern KPI cards */
    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg, #1E293B, #111827
        );
        border: 1px solid #334155;
        border-top: 3px solid #10B981;
        border-radius: 14px;
        padding: 18px;
        min-height: 125px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
        transition: transform 0.2s ease,
                    border-color 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        border-color: #10B981;
    }

    /* KPI labels */
    [data-testid="stMetricLabel"] {
        color: #94A3B8;
        font-size: 14px;
        font-weight: 500;
    }

    /* KPI values */
    [data-testid="stMetricValue"] {
        color: #F8FAFC;
        font-size: clamp(20px, 2vw, 30px);
        font-weight: 700;
    }

    /* Page headings */
    h1 {
        font-weight: 750 !important;
        letter-spacing: -1px;
        color: #F8FAFC;
    }

    h2, h3 {
        color: #E2E8F0;
        font-weight: 600;
    }

    /* Sidebar appearance */
    [data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #334155;
    }

    /* Multiselect tags */
    [data-baseweb="tag"] {
        background-color: #064E3B !important;
        color: #D1FAE5 !important;
        border-radius: 6px;
    }

    [data-baseweb="tag"] span {
        color: #D1FAE5 !important;
    }

    /* Interactive buttons */
    .stButton > button,
    .stDownloadButton > button {
        border-radius: 8px;
        border: 1px solid #334155;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        border-color: #10B981;
        color: #10B981;
    }

    /* Data tables */
    [data-testid="stDataFrame"] {
        border: 1px solid #334155;
        border-radius: 10px;
        overflow: hidden;
    }

    /* Section dividers */
    hr {
        border-color: #334155 !important;
        opacity: 0.6;
    }

</style>
""", unsafe_allow_html=True)
# PriceIQ global Plotly chart theme
pio.templates["priceiq_dark"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",

        font=dict(
            family="Arial, sans-serif",
            size=13,
            color="#E2E8F0"
        ),

        title=dict(
            font=dict(
                size=18,
                color="#F8FAFC"
            ),
            x=0.02
        ),

        colorway=[
            "#10B981",
            "#38BDF8",
            "#A78BFA",
            "#F59E0B",
            "#F472B6",
            "#14B8A6",
            "#818CF8",
            "#FB923C"
        ],

        xaxis=dict(
            gridcolor="#263449",
            linecolor="#334155",
            tickfont=dict(color="#CBD5E1"),
            zerolinecolor="#475569",
            automargin=True
        ),

        yaxis=dict(
            gridcolor="#263449",
            linecolor="#334155",
            tickfont=dict(color="#CBD5E1"),
            zerolinecolor="#475569",
            automargin=True
        ),

        hoverlabel=dict(
            bgcolor="#1E293B",
            bordercolor="#10B981",
            font=dict(
                color="#F8FAFC",
                size=13
            )
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1")
        ),

        margin=dict(
            l=45,
            r=30,
            t=65,
            b=45
        )
    )
)

pio.templates.default = "plotly_dark+priceiq_dark"
# Dataset path
DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "Cleaned_Algorithmic_Pricing_Dataset.xlsx"
)

# Load and cache dataset
@st.cache_data
def load_data():

    # Validate dataset file
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Dataset file not found: {DATA_PATH.name}"
        )

    # Load Excel dataset
    df = pd.read_excel(
        DATA_PATH,
        sheet_name="Cleaned Dataset"
    )

    # Validate empty dataset
    if df.empty:
        raise ValueError(
            "The dataset is empty."
        )

    # Required dataset schema
    required_columns = [
        "Transaction_ID",
        "Date",
        "Market_ID",
        "Market_Name",
        "Product_ID",
        "Product_Name",
        "Original_Price",
        "Selling_Price",
        "Units_Sold",
        "Revenue",
        "Competitor_Price",
        "Marketing_Spend",
        "Festival_Season",
        "Discount_Percent",
        "Treated_Market",
        "Treatment",
        "Intervention_Date",
        "Post_Treatment"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required dataset columns: "
            + ", ".join(missing_columns)
        )

    # Validate date values
    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    if df["Date"].notna().sum() == 0:
        raise ValueError(
            "The dataset contains no valid dates."
        )

    # Validate numeric fields
    numeric_columns = [
        "Original_Price",
        "Selling_Price",
        "Units_Sold",
        "Revenue",
        "Competitor_Price",
        "Marketing_Spend",
        "Discount_Percent"
    ]

    for column in numeric_columns:

     df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    # Replace infinite values with missing values
    df[column] = df[column].replace(
        [float("inf"), float("-inf")],
        float("nan")
    )

    # Validate essential analytics fields
    essential_columns = [
        "Market_Name",
        "Product_Name",
        "Selling_Price",
        "Units_Sold",
        "Revenue"
    ]

    for column in essential_columns:
        if df[column].notna().sum() == 0:
            raise ValueError(
                f"No valid values available in {column}."
            )

    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset loading failed: {e}")
    st.stop()
    
    # Synthetic Control dataset path
SYNTHETIC_PATH = (
    Path(__file__).resolve().parent.parent
    / "outputs"
    / "synthetic_results.csv"
)


# Load Synthetic Control results
@st.cache_data
def load_synthetic_data():

    # Check model output file
    if not SYNTHETIC_PATH.is_file():
        raise FileNotFoundError(
            f"Synthetic model file not found: "
            f"{SYNTHETIC_PATH.name}"
        )

    synthetic_df = pd.read_csv(SYNTHETIC_PATH)

    # Validate empty model output
    if synthetic_df.empty:
        raise ValueError(
            "Synthetic Control results are empty."
        )

    # Validate required columns
    required_columns = [
        "Date",
        "Period",
        "Treated_Market",
        "Actual_Revenue",
        "Counterfactual_Revenue",
        "Estimated_Revenue_Lift",
        "LOO_Sensitivity_Counterfactual"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in synthetic_df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing synthetic model columns: "
            + ", ".join(missing_columns)
        )

    # Validate dates
    synthetic_df["Date"] = pd.to_datetime(
        synthetic_df["Date"],
        errors="coerce"
    )

    if synthetic_df["Date"].isna().any():
        raise ValueError(
            "Synthetic results contain invalid dates."
        )

    if synthetic_df["Date"].duplicated().any():
        raise ValueError(
            "Duplicate dates found in synthetic results."
        )

    # Validate numeric model outputs
    numeric_columns = [
        "Actual_Revenue",
        "Counterfactual_Revenue",
        "Estimated_Revenue_Lift",
        "LOO_Sensitivity_Counterfactual"
    ]

    placebo_columns = [
        column for column in synthetic_df.columns
        if column.startswith("Placebo_Effect_")
    ]

    if not placebo_columns:
        raise ValueError(
            "Placebo test results are missing."
        )

    numeric_columns.extend(placebo_columns)

    for column in numeric_columns:

        synthetic_df[column] = pd.to_numeric(
            synthetic_df[column],
            errors="coerce"
        )

        synthetic_df[column] = synthetic_df[
            column
        ].replace(
            [float("inf"), float("-inf")],
            float("nan")
        )

        if synthetic_df[column].isna().any():
            raise ValueError(
                f"Invalid model values in {column}."
            )

    # Validate intervention periods
    required_periods = {
        "Pre-Intervention",
        "Post-Intervention"
    }

    available_periods = set(
        synthetic_df["Period"].dropna().unique()
    )

    if (
        synthetic_df["Period"].isna().any()
        or available_periods != required_periods
    ):
        raise ValueError(
            "Invalid or missing intervention periods."
        )

    synthetic_df = synthetic_df.sort_values(
        "Date"
    ).reset_index(drop=True)

    return synthetic_df
# Causal inference output files
CAUSAL_OUTPUT_PATH = (
    Path(__file__).resolve().parent.parent
    / "causal_inference"
    / "outputs"
)

@st.cache_data
def load_causal_results():

    results = {}

    # Required files and their expected schemas
    file_schemas = {

        "did": (
            "Difference_in_Differences_Results.xlsx",
            ["Metric", "Value"]
        ),

        "robustness": (
            "DiD_Robustness_Results.xlsx",
            ["Model", "Treatment_Effect", "P_Value"]
        ),

        "parallel_trends": (
            "Parallel_Trends_Results.xlsx",
            ["Test", "Coefficient", "P_Value",
             "Interpretation"]
        ),

        "overlap": (
            "Propensity_Overlap_Results.xlsx",
            ["Metric", "Value"]
        ),

        "restricted_sample": (
            "Restricted_Sample_Diagnostic.xlsx",
            ["Group", "Observations", "Markets", "Dates"]
        ),

        "placebo": (
            "Placebo_DiD_Results.xlsx",
            ["Metric", "Value"]
        ),

        "validation": (
            "Final_Model_Validation_Summary.xlsx",
            ["Model", "Treatment_Effect",
             "P_Value", "Interpretation"]
        ),

        "cate_market": (
            "CATE_By_Market.xlsx",
            ["Market_ID", "Market_Name",
             "mean", "median", "std", "count"]
        ),

        "cate_complete": (
            "Complete_CATE_Results.xlsx",
            ["Treatment_Effect", "Market_ID",
             "Market_Name", "Date", "Treated_Market",
             "Post_Treatment", "Treatment"]
        ),

        "model_comparison": (
            "DML_DiD_Model_Comparison.xlsx",
            ["Model", "Estimated_Effect",
             "Effect_Unit", "Inference_Status"]
        )
    }

    # Validate causal output directory
    if not CAUSAL_OUTPUT_PATH.is_dir():
        raise FileNotFoundError(
            "Causal inference output directory is missing."
        )

    # Validate and load every result file
    for key, (filename, required_columns) in file_schemas.items():

        file_path = CAUSAL_OUTPUT_PATH / filename

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Missing causal result file: {filename}"
            )

        try:
            result_df = pd.read_excel(file_path)

        except Exception as e:
            raise ValueError(
                f"Unable to read {filename}: {e}"
            ) from e

        if result_df.empty:
            raise ValueError(
                f"Empty causal result file: {filename}"
            )

        missing_columns = [
            column for column in required_columns
            if column not in result_df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Invalid schema in {filename}. "
                f"Missing columns: "
                + ", ".join(missing_columns)
            )

        # Validate metric identifiers
        if "Metric" in result_df.columns:

            if result_df["Metric"].isna().any():
                raise ValueError(
                    f"Missing metric names in {filename}"
                )

            if result_df["Metric"].duplicated().any():
                raise ValueError(
                    f"Duplicate metrics in {filename}"
                )

        # Validate model identifiers
        if "Model" in result_df.columns:

            if result_df["Model"].isna().any():
                raise ValueError(
                    f"Missing model names in {filename}"
                )

            if result_df["Model"].duplicated().any():
                raise ValueError(
                    f"Duplicate model names in {filename}"
                )

        results[key] = result_df

    return results


# Professional sidebar branding
st.sidebar.markdown("""
<div style="padding: 10px 0 15px 0;">
    <div style="
        color: #34D399;
        font-size: 36px;
        font-weight: 800;
        letter-spacing: -1px;
    ">
        PriceIQ
    </div>
    <div style="
        color: #94A3B8;
        font-size: 11px;
        letter-spacing: 1.5px;
        font-weight: 600;
    ">
        PRICING INTELLIGENCE ENGINE
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("#### Analytics Workspace")

navigation_icons = {
    "Overview": "📊",
    "Dataset": "🗃️",
    "Causal Analysis": "🔗",
    "Synthetic Control": "📈",
    "Pricing Simulator": "🧮",
    "Model Validation": "🛡️",
    "Final Report": "📋"
}

page = st.sidebar.radio(
    "Navigation",
    list(navigation_icons.keys()),
    format_func=lambda name: (
        f"{navigation_icons[name]}  {name}"
    ),
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("#### System Status")
st.sidebar.success("Dataset Connected")

st.sidebar.caption(
    f"{len(df):,} records | "
    f"{df['Market_Name'].nunique()} markets"
)

st.sidebar.divider()

st.sidebar.markdown("#### Project Information")

st.sidebar.markdown("**Zaalima Development**")
st.sidebar.caption("Data Analytics Internship")
st.sidebar.caption("Group 12 | Project 01")

st.sidebar.divider()

st.sidebar.link_button(
    "🔗 GitHub Repository",
    "https://github.com/Ritesh767says/Algorithmic-pricing-group12",
    width="stretch"
)

st.sidebar.caption("PriceIQ v1.0")
st.sidebar.caption("Algorithmic Pricing Analytics")
# Overview page
if page == "Overview":

    st.caption("01 / BUSINESS INTELLIGENCE")
    st.title("Pricing Analytics Dashboard")

    st.markdown(
        "Analyze pricing strategies, revenue impact "
        "and causal relationships."
    )

    st.divider()
        # Dashboard filters
    st.subheader("Filter Analytics")

    filter1, filter2 = st.columns(2)

    markets = sorted(df["Market_Name"].dropna().unique())
    products = sorted(df["Product_Name"].dropna().unique())

    selected_markets = filter1.multiselect(
        "Select Markets",
        options=markets,
        default=markets
    )

    selected_products = filter2.multiselect(
        "Select Products",
        options=products,
        default=products
    )
        # Date range filter
    min_date = df["Date"].min().date()
    max_date = df["Date"].max().date()

    selected_dates = st.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    # Validate market and product selections
    if not selected_markets or not selected_products:
        st.warning(
            "Please select at least one market and one product to continue."
        )
        st.stop()
    filtered_df = df[
        df["Market_Name"].isin(selected_markets)
        & df["Product_Name"].isin(selected_products)
    ].copy()

       # Validate date range selection
    if len(selected_dates) != 2:
        st.warning(
            "Please select both start and end dates."
        )
        st.stop()

    start_date, end_date = selected_dates

    if start_date > end_date:
        st.error(
            "Start date cannot be after the end date."
        )
        st.stop()

    # Apply date range filter
    filtered_df = filtered_df[
        filtered_df["Date"].dt.date.between(
            start_date, end_date
        )
    ].copy()

    # Handle empty filtered dataset
    if filtered_df.empty:
        st.warning(
            "No records found for the selected filters. "
            "Please change your market, product or date range."
        )
        st.stop()

    st.caption(f"Selected Records: {len(filtered_df):,}")
    

    st.divider()

    # Calculate KPI values   
    total_revenue = filtered_df["Revenue"].sum(min_count=1)
    total_sales = filtered_df["Units_Sold"].sum(min_count=1)
    average_price = filtered_df["Selling_Price"].mean()
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"₹{total_revenue / 10000000:,.2f} Cr"
        if pd.notna(total_revenue) else "N/A"
    )

    col2.metric(
        "Total Units Sold",
        f"{total_sales:,.0f}"
        if pd.notna(total_sales) else "N/A"
    )

    col3.metric(
        "Average Selling Price",
        f"₹{average_price:,.2f}"
        if pd.notna(average_price) else "N/A",
        help=(
            "Arithmetic mean of non-missing selling prices "
            "in the selected records. Not weighted by units sold."
        )
    )
       # Dynamic Synthetic Control impact KPI
    try:
        overview_synthetic = load_synthetic_data()

        overview_post = overview_synthetic[
            overview_synthetic["Period"] == "Post-Intervention"
        ].copy()

        overview_impact = overview_post[
            "Estimated_Revenue_Lift"
        ].mean()

        overview_counterfactual = overview_post[
            "Counterfactual_Revenue"
        ].mean()

        if (
            pd.notna(overview_impact)
            and pd.notna(overview_counterfactual)
            and overview_counterfactual > 0
        ):
            overview_lift = (
                overview_impact / overview_counterfactual
            ) * 100

            col4.metric(
                "Estimated Revenue Impact",
                f"{overview_lift:.2f}%",
               delta=f"{overview_impact:+,.2f} INR/day",
delta_color="normal",
                help=(
                    "Synthetic Control estimate for the "
                    "full treated market cohort."
                )
            )

        else:
            col4.metric(
                "Estimated Revenue Impact",
                "N/A"
            )

    except Exception as e:
        col4.metric(
            "Estimated Revenue Impact",
            "N/A"
        )
        st.warning(f"SCM results unavailable: {e}")

    st.caption(
        "SCM impact represents the post-intervention daily "
        "average for the full treated market cohort "
        "(Delhi, Mumbai, Lucknow and Pune). "
        "This estimate is independent of the selected filters."
    )

    st.info(
        "The current SCM placebo p-value is 0.059. "
        "The estimated impact is not statistically significant "
        "at the 5% level and is not a confirmed causal effect."
    )

    st.caption(
        "KPIs use available values. Missing revenue "
        "and sales values are excluded from totals."
    )
        # Dynamic data quality overview
    st.divider()
    st.subheader("Data Quality Overview")

    selected_records = len(filtered_df)

    kpi_fields = [
        "Revenue",
        "Units_Sold",
        "Selling_Price"
    ]

    valid_revenue = filtered_df["Revenue"].notna().sum()
    valid_sales = filtered_df["Units_Sold"].notna().sum()
    valid_price = filtered_df["Selling_Price"].notna().sum()

    total_values = selected_records * len(kpi_fields)

    valid_values = (
        valid_revenue + valid_sales + valid_price
    )

    completeness = (
        valid_values / total_values * 100
        if total_values > 0 else 0
    )

    dq1, dq2, dq3, dq4 = st.columns(4)

    dq1.metric(
        "Selected Records",
        f"{selected_records:,}"
    )

    dq2.metric(
        "KPI Data Completeness",
        f"{completeness:.2f}%"
    )

    dq3.metric(
        "Non-Missing Revenue Records",
        f"{valid_revenue:,}"
    )

    dq4.metric(
        "Non-Missing Sales Records",
        f"{valid_sales:,}"
    )

    quality_df = pd.DataFrame({
        "KPI Field": [
            "Revenue",
            "Units Sold",
            "Selling Price"
        ],
        "Non-Missing Records": [
            valid_revenue,
            valid_sales,
            valid_price
        ],
        "Missing Records": [
            selected_records - valid_revenue,
            selected_records - valid_sales,
            selected_records - valid_price
        ]
    })

    quality_df["Completeness (%)"] = (
        quality_df["Non-Missing Records"]
        / selected_records * 100
    ).round(2)

    st.dataframe(
        quality_df,
        width="stretch",
        hide_index=True
    )

    quality_fig = px.bar(
        quality_df,
        x="KPI Field",
        y=["Non-Missing Records", "Missing Records"],
        barmode="stack",
        title="KPI Field Data Quality",
        color_discrete_map={
            "Non-Missing Records": "#10B981",
            "Missing Records": "#EF4444"
        },
        labels={
            "value": "Number of Records",
            "variable": "Data Status"
        }
    )

    st.plotly_chart(
        quality_fig,
        width="stretch", theme=None
    )

    st.caption(
        "Completeness is calculated for Revenue, Units Sold "
        "and Selling Price within the selected filters. "
        "Non-missing values are not necessarily error-free."
    )

    st.divider()

    # Revenue trend
    st.subheader("Revenue Trend Analysis")

    revenue_trend = (
      filtered_df.dropna(subset=["Date", "Revenue"])
        .groupby("Date", as_index=False)["Revenue"]
        .sum(min_count=1)
        .sort_values("Date")
    )

    fig = px.line(
        revenue_trend,
        x="Date",
        y="Revenue",
        title="Daily Revenue Trend",
        labels={"Revenue": "Revenue (INR)"}
    )

    fig.update_traces(
        line_color="#10B981",
        line_width=2
    )

    st.plotly_chart(fig, width="stretch", theme=None)

    st.caption(
        "Revenue trend excludes records with "
        "missing dates or revenue."
    )
        # Product-wise sales analysis
    st.divider()

    st.subheader("Product-wise Sales Analysis")

    product_sales = (
        filtered_df.dropna(subset=["Units_Sold"])
        .groupby("Product_Name", as_index=False)["Units_Sold"]
        .sum(min_count=1)
        .sort_values("Units_Sold", ascending=False)
    )

    product_fig = px.bar(
        product_sales,
        x="Product_Name",
        y="Units_Sold",
        color="Product_Name",
        title="Sales by Product",
        labels={
            "Product_Name": "Product",
            "Units_Sold": "Units Sold"
        }
    )

    product_fig.update_layout(showlegend=False)

    st.plotly_chart(product_fig, width="stretch", theme=None)

# Dataset page
    # Market-wise revenue analysis
    st.divider()

    st.subheader("Market-wise Revenue Analysis")

    market_revenue = (
        filtered_df.dropna(subset=["Revenue"])
        .groupby("Market_Name", as_index=False)["Revenue"]
        .sum(min_count=1)
        .sort_values("Revenue", ascending=False)
    )

    market_fig = px.bar(
        market_revenue,
        x="Market_Name",
        y="Revenue",
        color="Revenue",
        color_continuous_scale="Teal",
        title="Revenue by Market",
        labels={
            "Market_Name": "Market",
            "Revenue": "Revenue (INR)"
        }
    )

    st.plotly_chart(market_fig, width="stretch", theme=None)
elif page == "Dataset":

    st.caption("02 / DATA EXPLORATION")
    st.title("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", f"{len(df):,}")
    col2.metric("Total Columns", len(df.columns))
    col3.metric("Markets", df["Market_Name"].nunique())

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(100),
        width="stretch"
    )

    st.subheader("Data Quality Report")

    missing_values = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(
        missing_values,
        width="stretch"
    )

    st.warning(
        "Some fields contain missing values. "
        "Intervention dates may be absent for "
        "control markets."
    )
    
    # Causal Analysis page
elif page == "Causal Analysis":

    st.caption("03 / CAUSAL INTELLIGENCE")
    st.title("Causal Inference Analysis")

    st.markdown(
        "Evaluate the estimated impact of algorithmic "
        "pricing interventions on market revenue."
    )

    st.caption(
        "Methods: Difference-in-Differences and "
        "Double Machine Learning"
    )

    st.info(
        "Displaying saved notebook results. "
        "Exported model files are awaiting integration."
    )

    st.divider()

    # Causal Model Results
   
    try:
        causal_results = load_causal_results()

        did_metrics = (
            causal_results["did"]
            .set_index("Metric")["Value"]
        )

        model_results = (
            causal_results["validation"]
            .set_index("Model")
        )

        did_effect = float(
            did_metrics["DiD Treatment Effect"]
        )

        did_pvalue = float(
            did_metrics["Clustered P-value"]
        )

        original_dml = float(
            model_results.loc[
                "Original Linear DML",
                "Treatment_Effect"
            ]
        )

        revised_dml = float(
            model_results.loc[
                "Revised Market-Level DML",
                "Treatment_Effect"
            ]
        )

        st.success(
            "Causal Inference Excel Results Connected"
        )

    except Exception as e:
        st.error(
            f"Causal result loading failed: {e}"
        )
        st.stop()


    st.subheader("Causal Impact Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "DiD Treatment Effect",
        f"₹{did_effect:,.2f}"
    )

    c2.metric(
        "Original DML ATE",
        f"₹{original_dml:,.2f}"
    )

    c3.metric(
        "Revised DML ATE",
        f"₹{revised_dml:,.2f}"
    )

    c4.metric(
        "DiD P-value",
        f"{did_pvalue:.2e}"
    )

    st.caption(
        "Source: Algorithmic_Pricing_Analysis.ipynb. "
        "Estimates are expressed in revenue currency units."
    )

    st.divider()

    st.subheader("Analysis Coverage")

    a1, a2, a3, a4 = st.columns(4)

    a1.metric("Market-Day Observations", "13,303")
    a2.metric("Total Markets", "20")
    a3.metric("Treated Markets", "4")
    a4.metric("Control Markets", "16")

    st.caption(
        "Treated Markets: Delhi, Mumbai, Lucknow and Pune."
    )

    st.warning(
        "The models produce conflicting estimates. "
        "Parallel trends and propensity overlap concerns "
        "limit causal interpretation. Revised DML "
        "inference is invalid due to a covariance warning."
    )

    st.divider()
        # Causal Model Comparison Chart
    st.subheader("Causal Model Comparison")

    causal_comparison = pd.DataFrame({
        "Model": [
            "Difference-in-Differences",
            "Original Linear DML",
            "Revised Market-Level DML"
        ],
        "Estimated Effect": [
            did_effect,
            original_dml,
            revised_dml
        ],
        "Validation Status": [
            "Parallel trends concern",
            "Identification and overlap concerns",
            "Invalid statistical inference"
        ]
    })

    causal_comparison["Direction"] = (
        causal_comparison["Estimated Effect"]
        .apply(
            lambda x: "Positive Effect"
            if x > 0 else "Negative Effect"
        )
    )

    causal_fig = px.bar(
        causal_comparison,
        x="Model",
        y="Estimated Effect",
        color="Direction",
        text="Estimated Effect",
        hover_data=["Validation Status"],
        title="Estimated Revenue Impact Across Models",
        color_discrete_map={
            "Positive Effect": "#10B981",
            "Negative Effect": "#EF4444"
        },
        labels={
            "Estimated Effect": "Revenue Impact (INR)"
        }
    )

    causal_fig.update_traces(
        texttemplate="₹%{text:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    causal_fig.add_hline(
        y=0,
        line_dash="dot",
        line_color="gray"
    )

    causal_fig.update_layout(
        height=500,
        xaxis_title="Causal Model",
        legend_title_text="Effect Direction",
        yaxis_range=[-170000, 190000]
    )

    st.plotly_chart(
        causal_fig,
        width="stretch", theme=None
    )

    st.dataframe(
        causal_comparison[
            [
                "Model",
                "Estimated Effect",
                "Validation Status"
            ]
        ],
        width="stretch",
        hide_index=True
    )

    st.warning(
        "The models disagree on the direction and "
        "magnitude of the estimated effect. These "
        "estimates are not necessarily directly "
        "comparable and should not be treated as "
        "confirmed causal impacts."
    )

    st.divider()
        # Difference-in-Differences Analysis
    st.subheader("Difference-in-Differences Analysis")

   
    did_se = float(
        did_metrics["Clustered Standard Error"]
    )

    did_ci_lower = float(
        did_metrics["Confidence Interval Lower"]
    )

    did_ci_upper = float(
        did_metrics["Confidence Interval Upper"]
    )

    parallel_results = (
        causal_results["parallel_trends"]
        .set_index("Test")
    )

    parallel_pvalue = float(
        parallel_results.loc[
            "Initial clustered test",
            "P_Value"
        ]
    )

    d1, d2, d3 = st.columns(3)

    d1.metric(
        "Clustered Standard Error",
        f"₹{did_se:,.2f}"
    )

    d2.metric(
        "Parallel Trends P-value",
        f"{parallel_pvalue:.4f}"
    )

    d3.metric(
        "Confidence Level",
        "95%"
    )

    st.caption(
        f"95% Confidence Interval: "
        f"₹{did_ci_lower:,.2f} to "
        f"₹{did_ci_upper:,.2f}"
    )

    # Parallel Trends and Revenue Gap Analysis
    st.divider()
    st.subheader("Pre-Treatment Diagnostic Analysis")

    st.markdown(
        "Evaluate historical revenue patterns before "
        "the pricing intervention."
    )

    parallel_graph_path = (
        CAUSAL_OUTPUT_PATH
        / "Pre_Treatement_Parallel_Trends.png.jpeg"
    )

    revenue_gap_path = (
        CAUSAL_OUTPUT_PATH
        / "Pre_Treatement_Revenue_Gap.png.jpeg"
    )

    graph_col1, graph_col2 = st.columns(2)

    with graph_col1:

        st.markdown("**Parallel Trends Analysis**")

        if parallel_graph_path.is_file():

            st.image(
                str(parallel_graph_path),
                caption="Pre-Treatment Parallel Trends",
                width="stretch"
            )

        else:
            st.warning("Parallel trends image unavailable.")

    with graph_col2:

        st.markdown("**Revenue Gap Analysis**")

        if revenue_gap_path.is_file():

            st.image(
                str(revenue_gap_path),
                caption="Pre-Treatment Revenue Gap",
                width="stretch"
            )

        else:
            st.warning("Revenue gap image unavailable.")

    st.caption(
        "Source: Sameer's Causal Inference Model Outputs."
    )

    st.metric(
        "Parallel Trends P-value",
        f"{parallel_pvalue:.4f}"
    )

    st.warning(
        "A non-significant parallel trends test does not "
        "prove that the parallel trends assumption holds. "
        "The significant placebo result also raises "
        "concerns about causal identification."
    )

    st.divider()


    # Pre and Post Revenue Comparison
    did_revenue = pd.DataFrame({
        "Period": [
            "Pre-Intervention",
            "Post-Intervention",
            "Pre-Intervention",
            "Post-Intervention"
        ],
        "Market Group": [
            "Treated Markets",
            "Treated Markets",
            "Control Markets",
            "Control Markets"
        ],
        "Average Revenue": [
            573079.28,
            527655.39,
            701802.30,
            676343.32
        ]
    })

    did_fig = px.line(
        did_revenue,
        x="Period",
        y="Average Revenue",
        color="Market Group",
        markers=True,
        title="Pre vs Post Intervention Revenue",
        color_discrete_map={
            "Treated Markets": "#10B981",
            "Control Markets": "#38BDF8"
        },
        labels={
            "Average Revenue": "Average Daily Revenue (INR)"
        },
        category_orders={
            "Period": [
                "Pre-Intervention",
                "Post-Intervention"
            ]
        }
    )

    did_fig.update_traces(
        line_width=3,
        marker_size=12
    )

    did_fig.update_layout(
        height=450,
        hovermode="x unified",
        legend_title_text="Market Group"
    )

    st.plotly_chart(
        did_fig,
        width="stretch", theme=None
    )

    st.divider()
    st.subheader("Daily Revenue Trend Analysis")

    daily_revenue_path = (
        CAUSAL_OUTPUT_PATH
        / "Daily_Revenue_Trend.png.jpeg"
    )

    if daily_revenue_path.is_file():

        st.image(
            str(daily_revenue_path),
            caption="Daily Revenue Trend - Causal Model Output",
            width="stretch"
        )

        st.caption(
            "Source: Sameer's Causal Inference Analysis."
        )

        st.info(
            "This chart provides a descriptive view of "
            "historical revenue trends. Revenue changes "
            "alone do not establish causal effects."
        )

    else:
        st.warning(
            "Daily revenue trend image is unavailable."
        )


    st.dataframe(
        did_revenue,
        width="stretch",
        hide_index=True
    )

    st.warning(
        "The DiD estimate is statistically significant "
        "under the fitted model. However, the small "
        "number of treated markets and parallel trends "
        "concerns limit causal interpretation."
    )

    st.caption(
        "Source: Saved notebook results. The chart "
        "shows descriptive group averages, not the "
        "adjusted regression treatment effect."
    )

    st.divider()
        # Propensity Overlap Analysis
    st.subheader("Propensity Score Overlap Analysis")

    st.markdown(
        "Evaluate common support between treated "
        "and control observations."
    )

    overlap_lower = 0.135443
    overlap_upper = 0.202669
    control_overlap = 7.025743
    treated_overlap = 36.578171

    o1, o2, o3, o4 = st.columns(4)

    o1.metric(
        "Control Overlap",
        f"{control_overlap:.2f}%"
    )

    o2.metric(
        "Treated Overlap",
        f"{treated_overlap:.2f}%"
    )

    o3.metric(
        "Common Support Records",
        "1,135"
    )

    o4.metric(
        "Common Score Range",
        f"{overlap_lower:.3f} - {overlap_upper:.3f}"
    )

    
    st.divider()
    st.subheader("Propensity Score Overlap Analysis")

    overlap_metrics = (
        causal_results["overlap"]
        .set_index("Metric")["Value"]
    )

    overlap_lower = float(
        overlap_metrics["Common Range Lower Limit"]
    )

    overlap_upper = float(
        overlap_metrics["Common Range Upper Limit"]
    )

    control_count = int(
        overlap_metrics[
            "Control Observations in Common Range"
        ]
    )

    treated_count = int(
        overlap_metrics[
            "Treated Observations in Common Range"
        ]
    )

    control_overlap = float(
        overlap_metrics["Control Overlap Percentage"]
    )

    treated_overlap = float(
        overlap_metrics["Treated Overlap Percentage"]
    )

    total_retained = control_count + treated_count

    total_observations = int(
        did_metrics["Number of Observations"]
    )

    retained_percentage = (
        total_retained / total_observations * 100
        if total_observations > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Control Overlap",
        f"{control_overlap:.2f}%"
    )

    col2.metric(
        "Treated Overlap",
        f"{treated_overlap:.2f}%"
    )

    col3.metric(
        "Retained Observations",
        f"{total_retained:,}"
    )

    col4.metric(
        "Sample Retained",
        f"{retained_percentage:.2f}%"
    )

    st.info(
        f"Common propensity score range: "
        f"{overlap_lower:.4f} to {overlap_upper:.4f}"
    )

    overlap_df = pd.DataFrame({
        "Observation Group": [
            "Control",
            "Treated"
        ],
        "Within Common Support": [
            control_overlap,
            treated_overlap
        ],
        "Outside Common Support": [
            100 - control_overlap,
            100 - treated_overlap
        ]
    })

    overlap_fig = px.bar(
        overlap_df,
        x="Observation Group",
        y=[
            "Within Common Support",
            "Outside Common Support"
        ],
        barmode="stack",
        title="Propensity Score Common Support",
        color_discrete_map={
            "Within Common Support": "#10B981",
            "Outside Common Support": "#EF4444"
        },
        labels={
            "value": "Observations (%)",
            "variable": "Overlap Status"
        }
    )

    overlap_fig.update_layout(
        yaxis_range=[0, 100],
        legend_title_text="Overlap Status"
    )

    st.plotly_chart(
        overlap_fig,
        width="stretch", theme=None
    )

   
    # Original Propensity Score Overlap Visualization
    st.divider()
    st.subheader("Treatment Propensity Score Distribution")

    st.markdown(
        "Examine the overlap between treated and control "
        "observations using the original model visualization."
    )

    propensity_graph_path = (
        CAUSAL_OUTPUT_PATH
        / "Treatment_Propensity_Overlap.png"
    )

    if propensity_graph_path.is_file():

        st.image(
            str(propensity_graph_path),
            caption="Treatment Propensity Score Overlap",
            width="stretch"
        )

        st.caption(
            "Source: Sameer's original Causal Inference "
            "and Double Machine Learning outputs."
        )

    else:
        st.warning(
            "Treatment propensity overlap image unavailable."
        )

    st.info(
        f"Common support range: "
        f"{overlap_lower:.4f} to {overlap_upper:.4f}. "
        f"Only {retained_percentage:.2f}% of observations "
        "are retained within common support."
    )

    st.divider()



    st.warning(
        "Limited propensity score overlap indicates "
        "weak comparability between treated and "
        "control observations. DML estimates should "
        "not be interpreted as confirmed causal effects."
    )

    st.download_button(
        label="Download Propensity Overlap Report",
        data=overlap_df.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name="Propensity_Overlap_Report.csv",
        mime="text/csv",
        key="download_dynamic_overlap"
    )

    
        # CATE Distribution Analysis
    st.subheader("CATE Distribution Analysis")

    st.markdown(
        "Explore heterogeneous treatment effect "
        "estimates from the original Linear DML model."
    )

   
    # Dynamic CATE calculations from Excel results
    cate_data = causal_results["cate_complete"].copy()

    cate_effects = pd.to_numeric(
        cate_data["Treatment_Effect"],
        errors="coerce"
    ).dropna()

    if cate_effects.empty:
        st.error("No valid CATE estimates are available.")
        st.stop()

    cate_total = len(cate_effects)

    cate_positive = int((cate_effects > 0).sum())
    cate_negative = int((cate_effects < 0).sum())
    cate_zero = int((cate_effects == 0).sum())

    positive_effects = cate_positive
    negative_effects = cate_negative
    total_effects = cate_total

    cate_mean = cate_effects.mean()
    cate_min = cate_effects.min()
    cate_max = cate_effects.max()

    ct1, ct2, ct3, ct4 = st.columns(4)

    ct1.metric(
        "Mean CATE",
        f"₹{cate_mean:,.2f}"
    )

    ct2.metric(
        "Estimated Effects",
        f"{total_effects:,}"
    )

    ct3.metric(
        "Positive Effects",
        f"{positive_effects:,}"
    )

    ct4.metric(
        "Negative Effects",
        f"{negative_effects:,}"
    )

    st.caption(
        "KPI values are calculated directly from "
        "Complete_CATE_Results.xlsx. These estimates "
        "are exploratory, not confirmed causal effects."
    )


    cate_summary = pd.DataFrame({
        "Effect Direction": [
            "Positive",
            "Negative",
            "Zero"
        ],
        "Observations": [
            cate_positive,
            cate_negative,
            cate_zero
        ]
    })


    cate_fig = px.pie(
        cate_summary,
        names="Effect Direction",
        values="Observations",
        hole=0.60,
        title="Distribution of Estimated Effect Directions",
        color="Effect Direction",
      
        color_discrete_map={
            "Positive": "#10B981",
            "Negative": "#EF4444",
            "Zero": "#94A3B8"
        }

    )

    cate_fig.update_traces(
        textposition="inside",
        textinfo="percent+value"
    )

    cate_fig.update_layout(height=450)

    st.plotly_chart(
        cate_fig,
        width="stretch", theme=None
    )

    st.subheader("Treatment Effect Statistics")

   
    
    cate_statistics = pd.DataFrame({
        "Statistic": [
            "Total Observations",
            "Mean",
            "Standard Deviation",
            "Minimum",
            "25th Percentile",
            "Median",
            "75th Percentile",
            "Maximum"
        ],
        "Value": [
            cate_total,
            cate_effects.mean(),
            cate_effects.std(),
            cate_effects.min(),
            cate_effects.quantile(0.25),
            cate_effects.median(),
            cate_effects.quantile(0.75),
            cate_effects.max()
        ],
        "Unit": [
            "Count",
            "INR",
            "INR",
            "INR",
            "INR",
            "INR",
            "INR",
            "INR"
        ]
    })

    cate_statistics["Value"] = (
        cate_statistics["Value"].round(2)
    )



    st.dataframe(
        cate_statistics,
        width="stretch",
        hide_index=True
    )

    st.warning(
        "These CATE estimates come from the original "
        "Linear DML model, which has identification "
        "and propensity overlap concerns. Positive "
        "estimates do not establish actual revenue gains."
    )

    
    st.caption(
        "Source: Integrated CATE model output files."
    )

    st.divider()
    st.subheader("CATE Model Visualizations")

    st.markdown(
        "Explore the distribution of estimated treatment "
        "effects and their variation across markets."
    )

    cate_distribution_path = (
        CAUSAL_OUTPUT_PATH / "CATE_Distribution.png"
    )

    cate_market_graph_path = (
        CAUSAL_OUTPUT_PATH / "CATE_By_Market.png"
    )

    cate_graph1, cate_graph2 = st.columns(2)

    with cate_graph1:

        st.markdown("**Treatment Effect Distribution**")

        if cate_distribution_path.is_file():

            st.image(
                str(cate_distribution_path),
                caption="CATE Distribution",
                width="stretch"
            )

        else:
            st.warning("CATE distribution image unavailable.")

    with cate_graph2:

        st.markdown("**Market-Level Treatment Effects**")

        if cate_market_graph_path.is_file():

            st.image(
                str(cate_market_graph_path),
                caption="CATE by Market",
                width="stretch"
            )

        else:
            st.warning("Market-wise CATE image unavailable.")

    st.caption(
        "Source: Sameer's original Causal Inference outputs. "
        "These static images represent the full model sample "
        "and do not respond to dashboard filters."
    )

    st.warning(
        "CATE estimates are exploratory because of weak "
        "propensity overlap and identification concerns. "
        "They should not be interpreted as confirmed "
        "market-level causal effects."
    )

    st.divider()
    st.subheader("Market-wise CATE Analysis")

    st.markdown(
        "Compare estimated treatment effects "
        "across individual markets."
    )


    market_cate = causal_results["cate_market"].copy()

    market_cate = market_cate.rename(columns={
        "Market_Name": "Market",
        "mean": "Average Effect",
        "median": "Median Effect",
        "std": "Standard Deviation",
        "count": "Observations"
    })

    market_cate = market_cate.sort_values(
        "Average Effect",
        ascending=False
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Markets",
        market_cate["Market"].nunique()
    )

    col2.metric(
        "Highest Estimated Effect",
        market_cate.iloc[0]["Market"]
    )

    col3.metric(
        "Lowest Estimated Effect",
        market_cate.iloc[-1]["Market"]
    )

    selected_cate_markets = st.multiselect(
        "Select Markets for CATE Analysis",
        options=market_cate["Market"].tolist(),
        default=market_cate["Market"].tolist(),
        key="cate_market_filter"
    )

    filtered_cate = market_cate[
        market_cate["Market"].isin(selected_cate_markets)
    ].copy()

    if filtered_cate.empty:
        st.warning("Please select at least one market.")

    else:
        cate_market_fig = px.bar(
            filtered_cate,
            x="Average Effect",
            y="Market",
            orientation="h",
            color="Average Effect",
            color_continuous_scale="RdYlGn",
            color_continuous_midpoint=0,
            title="Estimated Treatment Effect by Market",
            hover_data=[
                "Median Effect",
                "Standard Deviation",
                "Observations"
            ]
        )

        cate_market_fig.update_layout(
            height=max(450, len(filtered_cate) * 32),
            yaxis={"categoryorder": "total ascending"},
            xaxis_title="Estimated Treatment Effect (INR)",
            yaxis_title="Market"
        )

        st.plotly_chart(
            cate_market_fig,
            width="stretch", theme=None
        )

        st.subheader("Market-level CATE Results")

        st.dataframe(
            filtered_cate.round(2),
            width="stretch",
            hide_index=True
        )

        st.download_button(
            label="Download Market-wise CATE Results",
            data=filtered_cate.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Market_Wise_CATE_Results.csv",
            mime="text/csv",
            key="download_market_cate"
        )

    st.warning(
        "Market-level CATE estimates are exploratory. "
        "They should not be treated as confirmed causal "
        "effects because of model identification and "
        "propensity overlap limitations."
    )

        # Causal DAG Visualization
    st.subheader("Causal DAG Visualization")

    st.markdown(
        "Explore the assumed causal relationships "
        "between pricing interventions, market "
        "conditions and revenue outcomes."
    )

   
    dag_path = (
        CAUSAL_OUTPUT_PATH
        / "Algorithmic_Pricing_Causal_DAG.png"
    )

    if dag_path.exists():

        try:
            st.image(
                str(dag_path),
                caption="Causal Directed Acyclic Graph",
                width="stretch"
            )

            st.caption(
                "Source: Causal Inference model output."
            )

            st.info(
                "The DAG represents assumed causal "
                "relationships. It does not independently "
                "prove causality."
            )

        except Exception as e:
            st.error(f"DAG loading failed: {e}")

    else:

        st.info(
            "Causal DAG visualization is awaiting "
            "the exported model image."
        )

        st.caption(
            "Expected file: "
            "causal_inference/outputs/Causal_DAG.png"
        )

    st.divider()
        # Causal Model Validation Summary
    st.subheader("Causal Model Validation Summary")

    st.markdown(
        "Evaluate statistical reliability, robustness "
        "and identification limitations across models."
    )

   
    validation_summary = (
        causal_results["validation"].copy()
    )

    validation_summary["Effect Unit"] = (
        validation_summary["Model"].apply(
            lambda model: "Log Revenue"
            if model == "Log Revenue DiD"
            else "INR"
        )
    )

    validation_summary = validation_summary.rename(
        columns={
            "Treatment_Effect": "Estimated Effect",
            "P_Value": "P-value",
            "Interpretation": "Validation Status"
        }
    )

    validation_summary["P-value"] = (
        validation_summary["P-value"].apply(
            lambda value: f"{value:.6g}"
            if pd.notna(value)
            else "Not Validated"
        )
    )

    validation_summary = validation_summary[[
        "Model",
        "Estimated Effect",
        "Effect Unit",
        "P-value",
        "Validation Status"
    ]]

    st.dataframe(
        validation_summary,
        width="stretch",
        hide_index=True
    )

    st.divider()

    # Placebo Test
    st.subheader("Placebo Test Analysis")

    p1, p2, p3 = st.columns(3)

    p1.metric(
        "Placebo Treatment Effect",
        "-₹6,268.53"
    )

    p2.metric(
        "Placebo P-value",
        "0.001032"
    )

    p3.metric(
        "Placebo Intervention Date",
        "01 Jan 2025"
    )

    st.warning(
        "The significant placebo effect indicates "
        "potential pre-existing trends or model "
        "misspecification before the actual intervention."
    )

    st.divider()

    # Final Causal Interpretation
    st.subheader("Final Causal Interpretation")

    st.markdown("""
    - **Difference-in-Differences:** Negative estimated
      revenue impact, with parallel trends concerns.

    - **Original DML:** Positive estimated impact,
      but weak propensity overlap limits reliability.

    - **Revised DML:** Negative estimated impact,
      with invalid statistical inference.

    - **Placebo Test:** Significant pre-intervention
      effect raises identification concerns.

    - **Restricted Sample:** Insufficient common support
      and rank-deficient regression design.
    """)

    st.warning(
        "The available evidence does not establish "
        "a reliable causal effect of the pricing "
        "intervention. Further model validation "
        "is required before business deployment."
    )

    st.caption(
        "Source: Final Model Validation Summary "
        "from saved causal inference notebook outputs."
    )

    st.divider()
        # Download Causal Analysis Results
    st.subheader("Download Causal Analysis Reports")

    st.markdown(
        "Export model estimates, validation results "
        "and diagnostic summaries for further analysis."
    )

    download_col1, download_col2 = st.columns(2)

    with download_col1:

        st.download_button(
            label="Download Model Comparison",
            data=causal_comparison.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Causal_Model_Comparison.csv",
            mime="text/csv",
            width="stretch"
        )

        st.download_button(
            label="Download DiD Revenue Analysis",
            data=did_revenue.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="DiD_Revenue_Analysis.csv",
            mime="text/csv",
            width="stretch"
        )

        st.download_button(
            label="Download Propensity Overlap",
            data=overlap_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Propensity_Overlap_Summary.csv",
            mime="text/csv",
            width="stretch"
        )

    with download_col2:

        st.download_button(
            label="Download CATE Statistics",
            data=cate_statistics.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="CATE_Statistics.csv",
            mime="text/csv",
            width="stretch"
        )

        st.download_button(
            label="Download Model Validation",
            data=validation_summary.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Causal_Model_Validation.csv",
            mime="text/csv",
            width="stretch"
        )

        st.download_button(
            label="Download CATE Effect Summary",
            data=cate_summary.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="CATE_Effect_Summary.csv",
            mime="text/csv",
            width="stretch"
        )

    st.caption(
        "Reports are generated from the available "
        "saved notebook summaries. Full model output "
        "files are pending integration."
    )

    st.divider()
# Synthetic Control page
elif page == "Synthetic Control":

    st.caption("04 / COUNTERFACTUAL ANALYTICS")
    st.title("Synthetic Control Analysis")

    st.markdown(
        "Compare actual revenue with estimated "
        "counterfactual revenue after the pricing intervention."
    )

    try:
        synthetic_df = load_synthetic_data()
    except Exception as e:
        st.error(f"Synthetic data loading failed: {e}")
        st.stop()

    st.success("Synthetic Control Model Connected")

    st.caption(
        "Treated Markets: Delhi, Mumbai, Lucknow and Pune"
    )

    st.caption(
        "Intervention Date: 1 July 2025"
    )

    post_df = synthetic_df[
        synthetic_df["Period"] == "Post-Intervention"
    ].copy()

    if post_df.empty:
        st.warning("Post-intervention data is unavailable.")
        st.stop()

    actual_revenue = post_df["Actual_Revenue"].mean()

    counterfactual_revenue = (
        post_df["Counterfactual_Revenue"].mean()
    )

    revenue_impact = (
        post_df["Estimated_Revenue_Lift"].mean()
    )

    revenue_lift = (
        revenue_impact / counterfactual_revenue * 100
        if counterfactual_revenue != 0
        else float("nan")
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Avg. Actual Revenue",
        f"₹{actual_revenue:,.2f}"
    )

    col2.metric(
        "Avg. Synthetic Revenue",
        f"₹{counterfactual_revenue:,.2f}"
    )

    col3.metric(
        "Estimated Daily Impact",
        f"₹{revenue_impact:,.2f}"
    )

    col4.metric(
        "Revenue Lift",
        f"{revenue_lift:.2f}%"
    )

    st.caption(
        "Post-intervention daily averages for the "
        "treated market cohort. Results are model estimates."
    )

    st.divider()
    
    
    
    
    
        # Actual vs Synthetic Revenue Chart
    st.subheader("Actual vs Synthetic Revenue")

    synthetic_fig = px.line(
        synthetic_df,
        x="Date",
        y=[
            "Actual_Revenue",
            "Counterfactual_Revenue"
        ],
        title="Revenue Comparison Over Time",
        labels={
            "value": "Revenue (INR)",
            "variable": "Revenue Type"
        },
        color_discrete_sequence=[
            "#10B981",
            "#38BDF8"
        ]
    )

    synthetic_fig.add_vline(
        x=pd.Timestamp("2025-07-01").timestamp() * 1000,
        line_dash="dash",
        line_color="#F59E0B",
        annotation_text="Pricing Intervention"
    )

    synthetic_fig.update_layout(
        hovermode="x unified",
        height=500,
        legend_title_text="Revenue Type"
    )

    st.plotly_chart(
        synthetic_fig,
        width="stretch", theme=None
    )

    st.caption(
        "The dashed line represents the pricing "
        "intervention on 1 July 2025."
    )

    st.divider()
        # Revenue Impact Trend Chart
    st.subheader("Estimated Revenue Impact Trend")

    impact_fig = px.line(
        synthetic_df,
        x="Date",
        y="Estimated_Revenue_Lift",
        title="Daily Estimated Revenue Impact",
        labels={
            "Estimated_Revenue_Lift": "Revenue Impact (INR)",
            "Date": "Date"
        }
    )

    impact_fig.update_traces(
        line_color="#A855F7",
        line_width=2
    )

    impact_fig.add_hline(
        y=0,
        line_dash="dot",
        line_color="gray"
    )

    impact_fig.add_vline(
        x=pd.Timestamp("2025-07-01").timestamp() * 1000,
        line_dash="dash",
        line_color="#F59E0B",
        annotation_text="Pricing Intervention"
    )

    impact_fig.update_layout(
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(
        impact_fig,
        width="stretch", theme=None
    )

    st.caption(
        "Positive values indicate revenue above the "
        "synthetic baseline. Negative values indicate "
        "revenue below the baseline. Pre-intervention "
        "differences represent model fit errors."
    )

    st.divider()
        # Donor Market Weights
    st.subheader("Donor Market Weights")

    donor_weights = pd.DataFrame({
        "Market": [
            "Bengaluru", "Ranchi", "Chennai",
            "Surat", "Kochi", "Chandigarh",
            "Nagpur", "Hyderabad", "Ahmedabad",
            "Indore", "Kolkata", "Patna", "Jaipur"
        ],
        "Weight": [
            22.31, 19.37, 13.20,
            12.36, 7.51, 5.88,
            5.10, 5.06, 3.54,
            2.61, 2.48, 0.39, 0.17
        ]
    })

    donor_fig = px.bar(
        donor_weights,
        x="Weight",
        y="Market",
        orientation="h",
        color="Weight",
        color_continuous_scale="Teal",
        text="Weight",
        title="Contribution of Donor Markets",
        labels={"Weight": "Donor Weight (%)"}
    )

    donor_fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    donor_fig.update_layout(
        height=550,
        yaxis_autorange="reversed",
        coloraxis_showscale=False,
        xaxis_range=[0, 26]
    )

    st.plotly_chart(
        donor_fig,
        width="stretch", theme=None
    )

    st.caption(
        "Weights are taken from the model evaluation "
        "report. Only donor markets with weights "
        "above 0.1% are displayed."
    )

    st.divider()
        # Leave-One-Out Sensitivity Analysis
    st.subheader("Leave-One-Out Sensitivity Analysis")

    baseline_impact = post_df[
        "Estimated_Revenue_Lift"
    ].mean()

    loo_impact = (
        post_df["Actual_Revenue"]
        - post_df["LOO_Sensitivity_Counterfactual"]
    ).mean()

    impact_difference = abs(
        loo_impact - baseline_impact
    )

    sensitivity_pct = (
        impact_difference / abs(baseline_impact) * 100
        if baseline_impact != 0
        else float("nan")
    )

    s1, s2, s3 = st.columns(3)

    s1.metric(
        "Baseline Impact",
        f"₹{baseline_impact:,.2f}"
    )

    s2.metric(
        "Impact Without Bengaluru",
        f"₹{loo_impact:,.2f}"
    )

    s3.metric(
        "Estimate Variation",
        f"{sensitivity_pct:.2f}%"
    )

    sensitivity_fig = px.line(
        synthetic_df,
        x="Date",
        y=[
            "Counterfactual_Revenue",
            "LOO_Sensitivity_Counterfactual"
        ],
        title="Baseline vs Leave-One-Out Model",
        labels={
            "value": "Estimated Revenue (INR)",
            "variable": "Model"
        },
        color_discrete_sequence=[
            "#38BDF8",
            "#F59E0B"
        ]
    )

    sensitivity_fig.update_layout(
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(
        sensitivity_fig,
        width="stretch", theme=None
    )

    st.info(
        "Removing Bengaluru tests sensitivity to "
        "the highest-weight donor. Similar estimates "
        "suggest limited dependence on this donor, "
        "but do not establish overall causal validity."
    )

    st.divider()
        # Placebo Test Visualization
    st.subheader("In-Space Placebo Test")

    placebo_columns = [
        col for col in synthetic_df.columns
        if col.startswith("Placebo_Effect_")
    ]

    placebo_fig = px.line(
        synthetic_df,
        x="Date",
        y=placebo_columns,
        title="Treated Effect vs Control Market Placebos",
        labels={
            "value": "Revenue Difference (INR)",
            "variable": "Market"
        }
    )

    placebo_fig.update_traces(
        line_color="#94A3B8",
        line_width=1,
        opacity=0.25,
        showlegend=False
    )

    placebo_fig.add_scatter(
        x=synthetic_df["Date"],
        y=synthetic_df["Estimated_Revenue_Lift"],
        mode="lines",
        name="Treated Cohort",
        line=dict(
            color="#10B981",
            width=3
        )
    )

    placebo_fig.add_hline(
        y=0,
        line_dash="dot",
        line_color="gray"
    )

    placebo_fig.add_vline(
        x=pd.Timestamp("2025-07-01").timestamp() * 1000,
        line_dash="dash",
        line_color="#F59E0B",
        annotation_text="Pricing Intervention"
    )

    placebo_fig.update_layout(
        height=500,
        hovermode="closest"
    )

    st.plotly_chart(
        placebo_fig,
        width="stretch", theme=None
    )

    p1, p2, p3 = st.columns(3)

    p1.metric("Post/Pre MSPE Ratio", "3.24")
    p2.metric("Placebo Ranking", "1 of 17")
    p3.metric("Permutation p-value", "0.059")

    st.caption(
        "Validation metrics are sourced from "
        "the model evaluation report."
    )

    st.warning(
        "The estimated effect is not statistically "
        "significant at the 5% significance level."
    )

    st.divider()
        # Model Evaluation Summary
    st.subheader("Model Evaluation Summary")

    pre_df = synthetic_df[
        synthetic_df["Period"] == "Pre-Intervention"
    ]

    pre_mspe = (
        pre_df["Estimated_Revenue_Lift"] ** 2
    ).mean()

    post_mspe = (
        post_df["Estimated_Revenue_Lift"] ** 2
    ).mean()

    pre_rmse = pre_mspe ** 0.5

    mspe_ratio = (
        post_mspe / pre_mspe
        if pre_mspe > 0
        else float("nan")
    )

    evaluation_df = pd.DataFrame({
        "Evaluation Metric": [
            "Pre-Treatment MSPE",
            "Post-Treatment MSPE",
            "Pre-Treatment RMSE",
            "Post/Pre MSPE Ratio",
            "Permutation p-value",
            "Leave-One-Out Variation",
            "Statistical Significance (5%)"
        ],
        "Result": [
            f"{pre_mspe:,.2f}",
            f"{post_mspe:,.2f}",
            f"₹{pre_rmse:,.2f}",
            f"{mspe_ratio:.2f}",
            "0.059",
            f"{sensitivity_pct:.2f}%",
            "Not Significant"
        ]
    })

    st.dataframe(
        evaluation_df,
        width="stretch",
        hide_index=True
    )

    st.subheader("Business Interpretation")

    st.markdown(
        f"""
        - **Estimated Daily Revenue Impact:**
          ₹{revenue_impact:,.2f}

        - **Estimated Revenue Lift:**
          {revenue_lift:.2f}%

        - **Sensitivity Variation:**
          {sensitivity_pct:.2f}%

        - **Recommendation:** Conduct further pricing
          experiments before implementing the strategy
          across all markets.
        """
    )

    st.warning(
        "The model suggests a negative revenue impact. "
        "However, the evidence is not statistically "
        "significant at the 5% level."
    )

    st.caption(
        "MSPE, RMSE and sensitivity metrics are calculated "
        "from the CSV. The permutation p-value is taken "
        "from the model evaluation report."
    )

    st.divider()
        # Download Synthetic Control Results
    st.subheader("Download Analysis Results")

    st.markdown(
        "Download synthetic control results and "
        "model evaluation metrics for further analysis."
    )

    download1, download2 = st.columns(2)

    with download1:
        st.download_button(
            label="Download Synthetic Control Results",
            data=synthetic_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="PriceIQ_Synthetic_Control_Results.csv",
            mime="text/csv",
            width="stretch"
        )

    with download2:
        st.download_button(
            label="Download Model Evaluation Report",
            data=evaluation_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="PriceIQ_Model_Evaluation.csv",
            mime="text/csv",
            width="stretch"
        )

    st.success(
        "Synthetic Control analysis is ready for review."
    )
    # Pricing Simulator page
elif page == "Pricing Simulator":

    st.caption("05 / PRICING STRATEGY")
    st.title("Interactive Pricing Simulator")

    st.markdown(
        "Simulate pricing strategies and explore "
        "potential changes in demand and revenue."
    )

    st.info(
        "This simulator uses historical data and "
        "user-defined demand elasticity assumptions "
        "for what-if scenario analysis."
    )

    st.divider()

    st.subheader("Select Market and Product")

    sim_col1, sim_col2 = st.columns(2)

    sim_markets = sorted(
        df["Market_Name"].dropna().unique()
    )

    selected_market = sim_col1.selectbox(
        "Select Market",
        options=sim_markets,
        key="sim_market"
    )

    market_data = df[
        df["Market_Name"] == selected_market
    ].copy()

    sim_products = sorted(
        market_data["Product_Name"]
        .dropna().unique()
    )

    selected_product = sim_col2.selectbox(
        "Select Product",
        options=sim_products,
        key="sim_product"
    )

    simulator_df = market_data[
        market_data["Product_Name"] == selected_product
    ].copy()

    st.caption(
        f"Selected Historical Records: "
        f"{len(simulator_df):,}"
    )

    st.divider()
    
        # Dynamic Baseline KPIs
    st.subheader("Historical Baseline Performance")

    baseline_df = simulator_df.dropna(
        subset=["Selling_Price", "Units_Sold", "Revenue"]
    ).copy()

    baseline_df = baseline_df[
        (baseline_df["Selling_Price"] > 0)
        & (baseline_df["Units_Sold"] >= 0)
        & (baseline_df["Revenue"] >= 0)
    ]

    if baseline_df.empty:
        st.warning(
            "No valid historical data is available "
            "for the selected market and product."
        )
        st.stop()

    baseline_units = baseline_df["Units_Sold"].sum()

    baseline_revenue = baseline_df["Revenue"].sum()

    if baseline_units <= 0 or baseline_revenue <= 0:
        st.warning(
            "Insufficient sales or revenue for simulation."
        )
        st.stop()

    baseline_price = baseline_revenue / baseline_units

    b1, b2, b3, b4 = st.columns(4)

    b1.metric(
        "Effective Average Price",
        f"₹{baseline_price:,.2f}"
    )

    b2.metric(
        "Historical Units Sold",
        f"{baseline_units:,.0f}"
    )

    b3.metric(
        "Historical Revenue",
        f"₹{baseline_revenue:,.2f}"
    )

    b4.metric(
        "Valid Records",
        f"{len(baseline_df):,}"
    )

    st.caption(
        f"Market: {selected_market} | "
        f"Product: {selected_product}"
    )

    st.caption(
        "Effective average price is calculated as "
        "total revenue divided by total units sold. "
        "Incomplete and invalid records are excluded."
    )

    st.divider()
        # Pricing Scenario Controls
    st.subheader("Configure Pricing Scenario")

    st.markdown(
        "Adjust pricing and demand sensitivity "
        "to explore different business scenarios."
    )

    s1, s2 = st.columns(2)

    with s1:

        price_change = st.slider(
            "Price Change (%)",
            min_value=-30,
            max_value=30,
            value=0,
            step=1,
            key="sim_price_change",
            help="Increase or decrease the current price."
        )

    with s2:

        demand_elasticity = st.slider(
            "Assumed Demand Elasticity",
            min_value=0.0,
            max_value=3.0,
            value=1.0,
            step=0.1,
            key="sim_elasticity",
            help="Assumed demand sensitivity to price changes."
        )

    if price_change > 0:
        st.info(
            f"Scenario: Increase price by {price_change}%."
        )

    elif price_change < 0:
        st.info(
            f"Scenario: Reduce price by {abs(price_change)}%."
        )

    else:
        st.info(
            "Scenario: Maintain the current price."
        )

    if demand_elasticity < 1:
        elasticity_type = "Inelastic Demand"

    elif demand_elasticity == 1:
        elasticity_type = "Unit Elastic Demand"

    else:
        elasticity_type = "Elastic Demand"

    st.caption(
        f"Demand Sensitivity: {elasticity_type}"
    )

    st.caption(
        "Demand elasticity is a user-defined assumption, "
        "not an estimate from the causal models."
    )

    st.divider()
        # Revenue Simulation Engine
    st.subheader("Simulated Business Performance")

    price_change_decimal = price_change / 100

    # Calculate simulated price
    simulated_price = baseline_price * (
        1 + price_change_decimal
    )

    # Calculate estimated demand
    demand_multiplier = max(
        0,
        1 - demand_elasticity * price_change_decimal
    )

    simulated_units = baseline_units * demand_multiplier

    # Calculate simulated revenue
    simulated_revenue = simulated_price * simulated_units

    # Calculate changes
    revenue_difference = (
        simulated_revenue - baseline_revenue
    )

    revenue_change_pct = (
        revenue_difference / baseline_revenue
    ) * 100

    demand_change_pct = (
        (simulated_units - baseline_units)
        / baseline_units
    ) * 100

    # Dynamic KPI Cards
    k1, k2, k3, k4 = st.columns(4)

    k1.metric(
        "Simulated Price",
        f"₹{simulated_price:,.2f}",
        f"{price_change:+.2f}%"
    )

    k2.metric(
        "Estimated Units Sold",
        f"{simulated_units:,.0f}",
        f"{demand_change_pct:+.2f}%"
    )

    k3.metric(
        "Estimated Revenue",
        f"₹{simulated_revenue:,.2f}",
        f"{revenue_change_pct:+.2f}%"
    )

    k4.metric(
        "Revenue Difference",
        f"₹{revenue_difference:,.2f}"
    )

    if revenue_change_pct > 0.000001:

        st.success(
            f"Under the selected assumptions, "
            f"revenue increases by "
            f"{revenue_change_pct:.2f}%."
        )

    elif revenue_change_pct < -0.000001:

        st.warning(
            f"Under the selected assumptions, "
            f"revenue decreases by "
            f"{abs(revenue_change_pct):.2f}%."
        )

    else:

        st.info(
            "Estimated revenue remains unchanged."
        )

    st.caption(
        "Simulation uses a linear demand response "
        "assumption and the selected historical baseline. "
        "Results are hypothetical scenarios, not "
        "validated forecasts or causal predictions."
    )

    st.divider()
        # Revenue Comparison Chart
    st.subheader("Historical vs Simulated Revenue")

    revenue_comparison = pd.DataFrame({
        "Scenario": [
            "Historical Revenue",
            "Simulated Revenue"
        ],
        "Revenue": [
            baseline_revenue,
            simulated_revenue
        ]
    })

    revenue_fig = px.bar(
        revenue_comparison,
        x="Scenario",
        y="Revenue",
        color="Scenario",
        text="Revenue",
        title="Revenue Performance Comparison",
        color_discrete_map={
            "Historical Revenue": "#64748B",
            "Simulated Revenue": "#10B981"
        },
        labels={
            "Revenue": "Revenue (INR)"
        }
    )

    revenue_fig.update_traces(
        texttemplate="₹%{text:,.0f}",
        textposition="outside",
        cliponaxis=False,
        width=0.45
    )

    revenue_fig.update_layout(
        height=450,
        showlegend=False,
        xaxis_title=None,
        yaxis_range=[
            0,
            max(baseline_revenue, simulated_revenue) * 1.20
        ]
    )

    st.plotly_chart(
        revenue_fig,
        width="stretch", theme=None
    )

    st.subheader("Business Performance Comparison")

    performance_comparison = pd.DataFrame({
        "Metric": [
            "Effective Price (INR)",
            "Units Sold",
            "Revenue (INR)"
        ],
        "Historical": [
            baseline_price,
            baseline_units,
            baseline_revenue
        ],
        "Simulated": [
            simulated_price,
            simulated_units,
            simulated_revenue
        ],
        "Change (%)": [
            price_change,
            demand_change_pct,
            revenue_change_pct
        ]
    })

    st.dataframe(
        performance_comparison.style.format({
            "Historical": "{:,.2f}",
            "Simulated": "{:,.2f}",
            "Change (%)": "{:+.2f}%"
        }),
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Historical and simulated values use the same "
        "selected market, product and historical period. "
        "Simulated results depend on assumed demand elasticity."
    )

    st.divider()
        # Multiple Pricing Scenario Comparison
    st.subheader("Multiple Pricing Scenario Comparison")

    st.markdown(
        "Compare alternative pricing strategies "
        "under the selected demand elasticity."
    )

    scenario_results = []

    for change in range(-30, 31, 5):

        change_decimal = change / 100

        scenario_price = baseline_price * (
            1 + change_decimal
        )

        scenario_units = baseline_units * max(
            0,
            1 - demand_elasticity * change_decimal
        )

        scenario_revenue = (
            scenario_price * scenario_units
        )

        scenario_impact = (
            (scenario_revenue - baseline_revenue)
            / baseline_revenue
        ) * 100

        scenario_results.append({
            "Price Change (%)": change,
            "Estimated Price": scenario_price,
            "Estimated Units": scenario_units,
            "Estimated Revenue": scenario_revenue,
            "Revenue Change (%)": scenario_impact
        })

    scenario_df = pd.DataFrame(scenario_results)

    scenario_df["Impact"] = (
        scenario_df["Revenue Change (%)"].apply(
            lambda x: "Revenue Increase"
            if x > 0.000001
            else "Revenue Decrease"
            if x < -0.000001
            else "No Change"
        )
    )

    scenario_fig = px.bar(
        scenario_df,
        x="Price Change (%)",
        y="Revenue Change (%)",
        color="Impact",
        text="Revenue Change (%)",
        title="Revenue Impact Across Pricing Scenarios",
        color_discrete_map={
            "Revenue Increase": "#10B981",
            "Revenue Decrease": "#EF4444",
            "No Change": "#64748B"
        },
        hover_data=[
            "Estimated Price",
            "Estimated Units",
            "Estimated Revenue"
        ]
    )

    scenario_fig.update_traces(
        texttemplate="%{text:+.1f}%",
        textposition="outside",
        cliponaxis=False
    )

    scenario_fig.add_hline(
        y=0,
        line_dash="dot",
        line_color="gray"
    )

    scenario_fig.update_layout(
        height=500,
        xaxis=dict(dtick=5),
        legend_title_text="Revenue Impact"
    )

    st.plotly_chart(
        scenario_fig,
        width="stretch", theme=None
    )

    st.subheader("Detailed Scenario Comparison")

    st.dataframe(
        scenario_df.style.format({
            "Price Change (%)": "{:+.0f}%",
            "Estimated Price": "₹{:,.2f}",
            "Estimated Units": "{:,.0f}",
            "Estimated Revenue": "₹{:,.2f}",
            "Revenue Change (%)": "{:+.2f}%"
        }),
        width="stretch",
        hide_index=True
    )

    st.caption(
        "All 13 scenarios use the same historical "
        "baseline and selected demand elasticity. "
        "Results are hypothetical and do not "
        "represent validated revenue forecasts."
    )

    st.divider()
        # Revenue Optimization Curve
    st.subheader("Revenue Optimization Analysis")

    st.markdown(
        "Identify the highest-revenue pricing scenario "
        "under the selected demand assumptions."
    )

    best_scenario = scenario_df.loc[
        scenario_df["Estimated Revenue"].idxmax()
    ]

    best_price_change = best_scenario["Price Change (%)"]
    best_price = best_scenario["Estimated Price"]
    best_revenue = best_scenario["Estimated Revenue"]
    best_revenue_change = best_scenario["Revenue Change (%)"]

    opt1, opt2, opt3, opt4 = st.columns(4)

    opt1.metric(
        "Best Price Change",
        f"{best_price_change:+.0f}%"
    )

    opt2.metric(
        "Simulated Optimal Price",
        f"₹{best_price:,.2f}"
    )

    opt3.metric(
        "Maximum Scenario Revenue",
        f"₹{best_revenue:,.2f}"
    )

    opt4.metric(
        "Potential Revenue Change",
        f"{best_revenue_change:+.2f}%"
    )

    optimization_fig = px.line(
        scenario_df,
        x="Price Change (%)",
        y="Estimated Revenue",
        markers=True,
        title="Revenue Optimization Curve",
        labels={
            "Estimated Revenue": "Estimated Revenue (INR)"
        }
    )

    optimization_fig.update_traces(
        line_color="#38BDF8",
        line_width=3,
        marker_size=8
    )

    optimization_fig.add_scatter(
        x=[best_price_change],
        y=[best_revenue],
        mode="markers+text",
        name="Best Tested Scenario",
        marker=dict(
            color="#10B981",
            size=16,
            symbol="star"
        ),
        text=["Maximum Revenue"],
        textposition="top center"
    )

    optimization_fig.add_hline(
        y=baseline_revenue,
        line_dash="dash",
        line_color="gray",
        annotation_text="Historical Revenue"
    )

    optimization_fig.update_layout(
        height=500,
        xaxis=dict(dtick=5),
        hovermode="x unified"
    )

    st.plotly_chart(
        optimization_fig,
        width="stretch", theme=None
    )

    st.subheader("Pricing Scenario Insights")

    if best_price_change > 0:

        st.success(
            f"Among the tested scenarios, increasing "
            f"the price by {best_price_change:.0f}% "
            f"produces the highest estimated revenue."
        )

    elif best_price_change < 0:

        st.success(
            f"Among the tested scenarios, reducing "
            f"the price by {abs(best_price_change):.0f}% "
            f"produces the highest estimated revenue."
        )

    else:

        st.info(
            "Maintaining the current price produces "
            "the highest revenue among tested scenarios."
        )

    st.warning(
        "This optimization is limited to 13 tested "
        "scenarios between -30% and +30%. Results "
        "depend on assumed demand elasticity and "
        "do not represent a validated pricing recommendation."
    )

    st.divider()
        # Download Pricing Simulation Reports
    st.subheader("Download Pricing Simulation Reports")

    st.markdown(
        "Export pricing scenarios, business performance "
        "and revenue optimization results."
    )

    simulation_report = pd.DataFrame([{
        "Market": selected_market,
        "Product": selected_product,
        "Valid Historical Records": len(baseline_df),
        "Historical Price": baseline_price,
        "Historical Units": baseline_units,
        "Historical Revenue": baseline_revenue,
        "Price Change (%)": price_change,
        "Assumed Demand Elasticity": demand_elasticity,
        "Simulated Price": simulated_price,
        "Estimated Units": simulated_units,
        "Estimated Revenue": simulated_revenue,
        "Revenue Difference": revenue_difference,
        "Revenue Change (%)": revenue_change_pct,
        "Best Tested Price Change (%)": best_price_change,
        "Best Tested Price": best_price,
        "Maximum Scenario Revenue": best_revenue,
        "Maximum Revenue Change (%)": best_revenue_change,
        "Method": "Linear demand response simulation",
        "Limitation": "Hypothetical scenario, not a validated forecast"
    }])

    scenario_export = scenario_df.copy()

    scenario_export.insert(
        0, "Market", selected_market
    )

    scenario_export.insert(
        1, "Product", selected_product
    )

    scenario_export["Assumed Demand Elasticity"] = (
        demand_elasticity
    )

    scenario_export["Limitation"] = (
        "Hypothetical scenario, not a validated forecast"
    )

    dl1, dl2, dl3 = st.columns(3)

    with dl1:

        st.download_button(
            label="Download Simulation Report",
            data=simulation_report.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Pricing_Simulation_Report.csv",
            mime="text/csv",
            width="stretch"
        )

    with dl2:

        st.download_button(
            label="Download All Pricing Scenarios",
            data=scenario_export.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Pricing_Scenario_Comparison.csv",
            mime="text/csv",
            width="stretch"
        )

    with dl3:

        st.download_button(
            label="Download Performance Comparison",
            data=performance_comparison.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Business_Performance_Comparison.csv",
            mime="text/csv",
            width="stretch"
        )

    st.caption(
        "Reports are generated dynamically using "
        "the selected market, product, price change "
        "and assumed demand elasticity."
    )

    st.divider()
    # Model Validation page
elif page == "Model Validation":

    st.caption("06 / STATISTICAL VALIDATION")
    st.title("Combined Model Validation")

    st.markdown(
        "Evaluate the reliability, robustness and "
        "limitations of causal inference and "
        "synthetic control models."
    )

    st.caption(
        "PriceIQ | Algorithmic Pricing Engine | Group 12"
    )

    st.divider()

    st.subheader("Model Validation Overview")

    v1, v2, v3, v4 = st.columns(4)

    v1.metric(
        "Model Frameworks",
        "3"
    )

    v2.metric(
        "Total Markets",
        "20"
    )

    v3.metric(
        "Treated Markets",
        "4"
    )

    v4.metric(
        "Control Markets",
        "16"
    )

    st.divider()

    st.subheader("Model Reliability Assessment")

    validation_overview = pd.DataFrame({
        "Model": [
            "Difference-in-Differences",
            "Double Machine Learning",
            "Synthetic Control"
        ],
        "Primary Concern": [
            "Parallel trends and significant placebo effect",
            "Weak overlap and conflicting estimates",
            "Placebo p-value above 0.05"
        ],
        "Validation Status": [
            "Further Validation Required",
            "Not Validated",
            "Limited Statistical Evidence"
        ]
    })

    st.dataframe(
        validation_overview,
        width="stretch",
        hide_index=True
    )

    st.warning(
        "The available model results do not establish "
        "a confirmed causal impact. Further validation "
        "is required before production deployment."
    )

    st.divider()
    st.subheader("Combined Model Performance Comparison")

    try:
        validation_synthetic = load_synthetic_data()

        validation_post = validation_synthetic[
            validation_synthetic["Period"] == "Post-Intervention"
        ]

        scm_effect = validation_post[
            "Estimated_Revenue_Lift"
        ].mean()

    except Exception:
        scm_effect = float("nan")

   
    try:
        validation_results = load_causal_results()

        validation_models = (
            validation_results["validation"]
            .set_index("Model")
        )

        model_comparison = pd.DataFrame({
            "Model": [
                "Difference-in-Differences",
                "Original Linear DML",
                "Revised Market-Level DML",
                "Synthetic Control"
            ],
            "Estimated Impact": [
                float(validation_models.loc[
                    "Original Revenue DiD",
                    "Treatment_Effect"
                ]),
                float(validation_models.loc[
                    "Original Linear DML",
                    "Treatment_Effect"
                ]),
                float(validation_models.loc[
                    "Revised Market-Level DML",
                    "Treatment_Effect"
                ]),
                scm_effect
            ],
            "Reliability": [
                "Pre-trend Concern",
                "Weak Overlap",
                "Invalid Inference",
                "Limited Evidence"
            ]
        })

    except Exception as e:
        st.error(f"Model validation loading failed: {e}")
        st.stop()



    comparison_fig = px.bar(
        model_comparison,
        x="Model",
        y="Estimated Impact",
        color="Reliability",
        title="Estimated Revenue Impact by Model",
        labels={
            "Estimated Impact": "Estimated Impact (INR)"
        },
        color_discrete_sequence=[
            "#F59E0B",
            "#EF4444",
            "#DC2626",
            "#3B82F6"
        ]
    )

    comparison_fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="gray"
    )

    st.plotly_chart(
        comparison_fig,
        width="stretch", theme=None
    )

    st.dataframe(
        model_comparison.style.format({
            "Estimated Impact": "₹{:,.2f}"
        }),
        width="stretch",
        hide_index=True
    )

    st.info(
        "These estimates use different model assumptions "
        "and estimands. They should not be interpreted "
        "as directly equivalent or confirmed causal effects."
    )

    st.divider()
    st.subheader("Statistical Significance Analysis")

    
    parallel_validation = (
        validation_results["parallel_trends"]
        .set_index("Test")
    )

    significance_df = pd.DataFrame({
        "Model / Test": [
            "Revenue DiD",
            "Log Revenue DiD",
            "Parallel Trends Test",
            "Placebo DiD",
            "Overlap-Restricted DiD",
            "Synthetic Control Placebo",
            "Original Linear DML",
            "Revised Market-Level DML"
        ],
        "P-Value": [
            validation_models.loc[
                "Original Revenue DiD", "P_Value"
            ],
            validation_models.loc[
                "Log Revenue DiD", "P_Value"
            ],
            parallel_validation.loc[
                "Initial clustered test", "P_Value"
            ],
            validation_models.loc[
                "Placebo DiD", "P_Value"
            ],
            validation_models.loc[
                "Overlap-Restricted DiD", "P_Value"
            ],
            0.059,
            validation_models.loc[
                "Original Linear DML", "P_Value"
            ],
            validation_models.loc[
                "Revised Market-Level DML", "P_Value"
            ]
        ]
    })

    significance_df["P-Value"] = pd.to_numeric(
        significance_df["P-Value"],
        errors="coerce"
    )



    significance_df["Statistical Status"] = (
        significance_df["P-Value"].apply(
            lambda p: "Unavailable / Not Validated"
            if pd.isna(p)
            else (
                "Significant"
                if p < 0.05
                else "Not Significant"
            )
        )
    )

    st.dataframe(
        significance_df.style.format({
            "P-Value": "{:.4g}"
        }, na_rep="N/A"),
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Statistical significance threshold: 0.05"
    )

    st.divider()

    st.subheader("Robustness Diagnostics")

    r1, r2, r3 = st.columns(3)

    r1.metric("Parallel Trends P-Value", "0.0549")
    r2.metric("Placebo DiD P-Value", "0.0010")
    r3.metric("SCM Placebo P-Value", "0.059")

    st.warning(
        "The significant DiD placebo effect raises "
        "concerns about causal identification. "
        "Synthetic Control is not statistically "
        "significant at the 5% level."
    )

    st.info(
        "Statistical significance alone does not "
        "establish a reliable causal relationship."
    )

    st.divider()
    st.subheader("Model Reliability Scorecard")

    reliability_df = pd.DataFrame({
        "Model": [
            "Difference-in-Differences",
            "Original Linear DML",
            "Revised Market-Level DML",
            "Synthetic Control"
        ],
        "Strength": [
            "Statistically significant estimate",
            "Captures treatment heterogeneity",
            "Market-level cross-fitting",
            "Counterfactual revenue estimation"
        ],
        "Limitation": [
            "Significant placebo and pre-trend concerns",
            "Weak propensity overlap",
            "Invalid statistical inference",
            "Limited statistical significance"
        ],
        "Decision Readiness": [
            "Further Validation Required",
            "Exploratory Only",
            "Not Validated",
            "Exploratory Only"
        ]
    })

    st.dataframe(
        reliability_df,
        width="stretch",
        hide_index=True
    )

    st.divider()

    st.subheader("Business Recommendations")

    b1, b2 = st.columns(2)

    with b1:
        st.success("Recommended Actions")

        st.markdown("""
        - Monitor pricing performance across markets.
        - Conduct controlled pricing experiments.
        - Improve treatment and control group overlap.
        - Validate demand elasticity assumptions.
        - Monitor revenue and sales continuously.
        """)

    with b2:
        st.warning("Actions to Avoid")

        st.markdown("""
        - Avoid immediate large-scale price changes.
        - Do not rely on a single model estimate.
        - Avoid treating simulations as forecasts.
        - Do not ignore significant placebo effects.
        - Avoid deployment without further validation.
        """)

    st.divider()

    st.subheader("Final Model Validation Verdict")

    st.warning(
        "Further Validation Required Before "
        "Production Deployment"
    )

    st.markdown(
        "The current analytical framework provides "
        "valuable exploratory insights into pricing "
        "performance. However, additional experiments "
        "and robustness checks are required before "
        "implementing automated pricing decisions."
    )

    st.divider()
    st.subheader("Download Model Validation Reports")

    st.markdown(
        "Export model comparison, statistical results "
        "and reliability assessments for further analysis."
    )

    d1, d2, d3 = st.columns(3)

    with d1:
        st.download_button(
            label="Download Model Comparison",
            data=model_comparison.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Combined_Model_Comparison.csv",
            mime="text/csv",
            width="stretch"
        )

    with d2:
        st.download_button(
            label="Download Statistical Report",
            data=significance_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Statistical_Validation_Report.csv",
            mime="text/csv",
            width="stretch"
        )

    with d3:
        st.download_button(
            label="Download Reliability Report",
            data=reliability_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="Model_Reliability_Report.csv",
            mime="text/csv",
            width="stretch"
        )

    st.caption(
        "Reports contain available model estimates "
        "and validation diagnostics. Results should "
        "not be treated as confirmed causal effects."
    )

    st.divider()
    # Final Executive Report page
elif page == "Final Report":

    st.caption("07 / EXECUTIVE REPORTING")
    st.title("Executive Pricing Intelligence Report")

    st.markdown(
        "A consolidated business report covering "
        "pricing performance, causal inference, "
        "synthetic control and strategic recommendations."
    )

    st.caption(
        "PriceIQ | Algorithmic Pricing Engine | Group 12"
    )

    st.divider()

    st.subheader("Project Overview")

    st.markdown("""
    **Project:** Causal Inference & Synthetic Control
    Engine for Algorithmic Pricing

    **Organization:** Zaalima Development

    **Domain:** Data Analytics

    **Team:** Group 12

    **Objective:** Evaluate the impact of pricing
    interventions on revenue and support data-driven
    pricing decisions.
    """)

    st.divider()

    st.subheader("Dataset Summary")

    e1, e2, e3, e4 = st.columns(4)

    e1.metric(
        "Total Records",
        f"{len(df):,}"
    )

    e2.metric(
        "Total Markets",
        df["Market_Name"].nunique()
    )

    e3.metric(
        "Total Products",
        df["Product_Name"].nunique()
    )

    e4.metric(
        "Analytical Frameworks",
        "3"
    )

    st.divider()

    st.subheader("Executive Summary")

    st.markdown("""
    This project evaluates algorithmic pricing
    interventions using three analytical frameworks:

    - Difference-in-Differences (DiD)
    - Double Machine Learning (DML)
    - Synthetic Control Method (SCM)

    The dashboard combines historical pricing
    analytics, counterfactual revenue estimation,
    model validation and interactive pricing
    simulations.
    """)

    st.warning(
        "Current results provide exploratory business "
        "insights. Further causal validation is required "
        "before automated pricing deployment."
    )

    st.divider()
    st.subheader("Key Business Findings")

    report_revenue = df["Revenue"].sum(min_count=1)
    report_units = df["Units_Sold"].sum(min_count=1)
    report_avg_price = df["Selling_Price"].mean()

    report_market = (
        df.groupby("Market_Name")["Revenue"]
        .sum(min_count=1)
        .dropna()
        .sort_values(ascending=False)
    )

    report_product = (
        df.groupby("Product_Name")["Units_Sold"]
        .sum(min_count=1)
        .dropna()
        .sort_values(ascending=False)
    )

    top_market = (
        report_market.index[0]
        if not report_market.empty else "N/A"
    )

    top_product = (
        report_product.index[0]
        if not report_product.empty else "N/A"
    )

    k1, k2, k3 = st.columns(3)

    k1.metric(
        "Total Revenue",
        f"₹{report_revenue / 10000000:,.2f} Cr"
    )

    k2.metric(
        "Total Units Sold",
        f"{report_units:,.0f}"
    )

    k3.metric(
        "Average Selling Price",
        f"₹{report_avg_price:,.2f}"
    )

    st.divider()

    k4, k5 = st.columns(2)

    k4.metric("Highest Revenue Market", top_market)
    k5.metric("Best Selling Product", top_product)

    st.subheader("Business Performance Highlights")

    market_summary = report_market.head(5).reset_index()

    market_report_fig = px.bar(
        market_summary,
        x="Revenue",
        y="Market_Name",
        orientation="h",
        title="Top 5 Markets by Revenue",
        color="Revenue",
        color_continuous_scale="Teal"
    )

    market_report_fig.update_layout(
        yaxis=dict(autorange="reversed")
    )

    product_summary = report_product.head(5).reset_index()

    product_report_fig = px.bar(
        product_summary,
        x="Units_Sold",
        y="Product_Name",
        orientation="h",
        title="Top 5 Products by Units Sold",
        color="Units_Sold",
        color_continuous_scale="Blues"
    )

    product_report_fig.update_layout(
        yaxis=dict(autorange="reversed")
    )

    chart1, chart2 = st.columns(2)

    with chart1:
        st.plotly_chart(
            market_report_fig,
            width="stretch", theme=None
        )

    with chart2:
        st.plotly_chart(
            product_report_fig,
            width="stretch", theme=None
        )

    st.caption(
        "Business findings are calculated from the "
        "complete available dataset. Missing values "
        "are excluded from the relevant calculations."
    )

    st.divider()
    
    st.subheader("Revenue Impact Summary")

    st.markdown(
        "Estimated revenue effects from causal inference "
        "and synthetic control models."
    )

   
    try:
        report_causal = load_causal_results()

        report_models = (
            report_causal["validation"]
            .set_index("Model")
        )

        report_did = float(
            report_models.loc[
                "Original Revenue DiD",
                "Treatment_Effect"
            ]
        )

        report_dml = float(
            report_models.loc[
                "Original Linear DML",
                "Treatment_Effect"
            ]
        )

        report_revised_dml = float(
            report_models.loc[
                "Revised Market-Level DML",
                "Treatment_Effect"
            ]
        )

        st.success("Causal Model Results Connected")

    except Exception as e:
        st.error(f"Executive report loading failed: {e}")
        st.stop()


    r1, r2, r3 = st.columns(3)

    r1.metric(
        "DiD Estimated Effect",
        f"₹{report_did:,.2f}"
    )

    r2.metric(
        "Original DML Effect",
        f"₹{report_dml:,.2f}"
    )

    r3.metric(
        "Revised DML Effect",
        f"₹{report_revised_dml:,.2f}"
    )

    st.caption(
        "Based on saved causal model results. "
        "DML inference requires further validation. "
        "These estimates are not directly equivalent."
    )

    st.divider()

    st.subheader("Synthetic Control Revenue Impact")

    report_scm_effect = float("nan")
    report_scm_lift = float("nan")
    report_actual = float("nan")
    report_counterfactual = float("nan")

    try:
        report_scm = load_synthetic_data()

        report_post = report_scm[
            report_scm["Period"] == "Post-Intervention"
        ]

        if report_post.empty:
            raise ValueError(
                "Post-intervention records unavailable."
            )

        report_actual = report_post[
            "Actual_Revenue"
        ].mean()

        report_counterfactual = report_post[
            "Counterfactual_Revenue"
        ].mean()

        report_scm_effect = report_post[
            "Estimated_Revenue_Lift"
        ].mean()

        if report_counterfactual != 0:
            report_scm_lift = (
                report_scm_effect /
                report_counterfactual * 100
            )

        s1, s2, s3, s4 = st.columns(4)

        s1.metric(
            "Avg. Actual Revenue",
            f"₹{report_actual:,.2f}"
        )

        s2.metric(
            "Avg. Synthetic Revenue",
            f"₹{report_counterfactual:,.2f}"
        )

        s3.metric(
            "Estimated Daily Impact",
            f"₹{report_scm_effect:,.2f}"
        )

        s4.metric(
            "Revenue Lift",
            f"{report_scm_lift:.2f}%"
        )

        report_revenue_comparison = pd.DataFrame({
            "Revenue Type": [
                "Actual Revenue",
                "Synthetic Revenue"
            ],
            "Revenue": [
                report_actual,
                report_counterfactual
            ]
        })

        report_impact_fig = px.bar(
            report_revenue_comparison,
            x="Revenue Type",
            y="Revenue",
            color="Revenue Type",
            text_auto=".2s",
            title="Actual vs Counterfactual Revenue",
            color_discrete_sequence=[
                "#10B981",
                "#3B82F6"
            ]
        )

        report_impact_fig.update_layout(
            showlegend=False
        )

        st.plotly_chart(
            report_impact_fig,
            width="stretch", theme=None
        )

        st.caption(
            "Post-intervention daily averages "
            "for the treated market cohort."
        )

    except Exception as e:
        st.warning(
            f"Synthetic results unavailable: {e}"
        )

    st.warning(
        "Synthetic control placebo p-value is "
        "approximately 0.059. The estimated impact "
        "is not statistically significant at the 5% "
        "level. DiD and DML estimates also have "
        "important identification limitations."
    )

    st.divider()

    st.subheader("Strategic Business Recommendations")

    st.markdown(
        "Recommended business actions based on "
        "pricing analysis and model validation."
    )

    recommendations_df = pd.DataFrame({
        "Strategic Area": [
            "Pricing Strategy",
            "Revenue Optimization",
            "Market Segmentation",
            "Controlled Experiments",
            "Model Improvement",
            "Performance Monitoring"
        ],
        "Recommendation": [
            "Avoid immediate large-scale price changes.",
            "Evaluate pricing scenarios before implementation.",
            "Analyze market-specific demand and revenue patterns.",
            "Conduct randomized A/B pricing experiments.",
            "Improve treatment overlap and causal identification.",
            "Continuously monitor revenue, demand and pricing KPIs."
        ],
        "Priority": [
            "High",
            "High",
            "Medium",
            "High",
            "High",
            "High"
        ]
    })

    st.dataframe(
        recommendations_df,
        width="stretch",
        hide_index=True
    )

    st.divider()

    st.subheader("Key Model Limitations")

    l1, l2 = st.columns(2)

    with l1:

        st.markdown("#### Causal Inference")

        st.warning(
            "DiD results have parallel trends and "
            "placebo test concerns."
        )

        st.warning(
            "Original and revised DML estimates "
            "show conflicting directions."
        )

        st.warning(
            "Limited treatment overlap affects "
            "causal identification."
        )

    with l2:

        st.markdown("#### Synthetic Control & Simulation")

        st.warning(
            "Synthetic control results are not "
            "statistically significant at the 5% level."
        )

        st.warning(
            "Pricing simulations depend on "
            "user-defined elasticity assumptions."
        )

        st.warning(
            "Revenue optimization does not include "
            "product costs or profit margins."
        )

    st.divider()

    st.subheader("Future Scope")

    st.markdown("""
    - Improve causal identification using additional data.
    - Validate price elasticity using controlled experiments.
    - Incorporate product costs and profit margins.
    - Develop market-specific pricing strategies.
    - Introduce automated model monitoring.
    - Validate models before production deployment.
    """)

    st.divider()

    st.subheader("Final Project Conclusion")

    st.markdown("""
    The PriceIQ Algorithmic Pricing Engine combines
    historical business analytics, causal inference,
    synthetic control, model validation and interactive
    pricing simulations into a unified decision-support
    dashboard.

    The project demonstrates how analytical models can
    support pricing strategy evaluation, revenue analysis
    and business decision-making.

    However, the current model estimates should be
    interpreted as exploratory findings rather than
    confirmed causal effects.
    """)

    st.info(
        "Final Recommendation: Use the dashboard for "
        "exploratory pricing analysis and controlled "
        "business experiments. Further validation is "
        "required before automated pricing deployment."
    )

    st.divider()

    st.subheader("Project Team")

    team_df = pd.DataFrame({
        "Team Member": [
            "Sailada Darshan",
            "MD Sameer",
            "Nimmathota Pranay",
            "Ritesh"
        ],
        "Responsibility": [
            "Data Collection and Cleaning",
            "Causal Inference and Double ML",
            "Synthetic Control and Evaluation",
            "Dashboard Development and Integration"
        ]
    })

    st.dataframe(
        team_df,
        width="stretch",
        hide_index=True
    )

    st.markdown(
        "[View Project on GitHub]"
        "(https://github.com/Ritesh767says/"
        "Algorithmic-pricing-group12)"
    )

    st.caption(
        "Developed by Group 12 | "
        "Data Analytics | Zaalima Development"
    )

    st.divider()
    
    st.subheader("Download Executive Reports")

    st.markdown(
        "Download consolidated business findings, "
        "model estimates and strategic recommendations."
    )

    executive_report = f"""
PRICEIQ - EXECUTIVE PRICING INTELLIGENCE REPORT
================================================

Organization: Zaalima Development
Project: Algorithmic Pricing Engine
Team: Group 12

DATASET SUMMARY
------------------------------------------------
Total Records: {len(df):,}
Total Markets: {df["Market_Name"].nunique()}
Total Products: {df["Product_Name"].nunique()}

BUSINESS PERFORMANCE
------------------------------------------------
Total Revenue: INR {report_revenue:,.2f}
Total Units Sold: {report_units:,.0f}
Average Selling Price: INR {report_avg_price:,.2f}
Highest Revenue Market: {top_market}
Best Selling Product: {top_product}

CAUSAL INFERENCE RESULTS
------------------------------------------------
DiD Estimated Effect: INR {report_did:,.2f}
Original DML Effect: INR {report_dml:,.2f}
Revised DML Effect: INR {report_revised_dml:,.2f}

SYNTHETIC CONTROL RESULTS
------------------------------------------------
Average Actual Revenue: INR {report_actual:,.2f}
Average Synthetic Revenue: INR {report_counterfactual:,.2f}
Estimated Daily Impact: INR {report_scm_effect:,.2f}
Revenue Lift: {report_scm_lift:.2f}%
Placebo P-value: 0.059

STRATEGIC RECOMMENDATIONS
------------------------------------------------
{recommendations_df.to_string(index=False)}

MODEL LIMITATIONS
------------------------------------------------
1. Parallel trends and placebo test concerns.
2. Conflicting DML model estimates.
3. Limited treatment overlap.
4. Synthetic control is not significant at 5%.
5. Pricing simulation uses assumed elasticity.
6. Product costs and profit margins are unavailable.

FINAL CONCLUSION
------------------------------------------------
The dashboard supports exploratory pricing analysis
and business decision-making. Further causal
validation is required before automated deployment.

PROJECT TEAM
------------------------------------------------
Sailada Darshan - Data Collection and Cleaning
MD Sameer - Causal Inference and Double ML
Nimmathota Pranay - Synthetic Control
Ritesh - Dashboard Development and Integration

GITHUB REPOSITORY
------------------------------------------------
https://github.com/Ritesh767says/Algorithmic-pricing-group12
"""

    executive_report = executive_report.replace(
        "nan", "N/A"
    )

    revenue_export_df = pd.DataFrame({
        "Metric": [
            "DiD Estimated Effect",
            "Original DML Effect",
            "Revised DML Effect",
            "Average Actual Revenue",
            "Average Synthetic Revenue",
            "Estimated Daily SCM Impact",
            "SCM Revenue Lift"
        ],
        "Value": [
            report_did,
            report_dml,
            report_revised_dml,
            report_actual,
            report_counterfactual,
            report_scm_effect,
            report_scm_lift
        ],
        "Unit": [
            "INR",
            "INR",
            "INR",
            "INR",
            "INR",
            "INR",
            "Percentage"
        ],
        "Interpretation": [
            "Parallel trends and placebo concerns",
            "Exploratory estimate",
            "Inference not validated",
            "Treated cohort daily average",
            "Estimated counterfactual daily average",
            "Not significant at 5% level",
            "Estimated percentage impact"
        ]
    })

    download1, download2, download3 = st.columns(3)

    with download1:
        st.download_button(
            label="Download Executive Report",
            data=executive_report.encode("utf-8"),
            file_name="PriceIQ_Executive_Report.txt",
            mime="text/plain",
            width="stretch"
        )

    with download2:
        st.download_button(
            label="Download Revenue Impact",
            data=revenue_export_df.to_csv(
                index=False,
                na_rep="N/A"
            ).encode("utf-8-sig"),
            file_name="PriceIQ_Revenue_Impact.csv",
            mime="text/csv",
            width="stretch"
        )

    with download3:
        st.download_button(
            label="Download Recommendations",
            data=recommendations_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="PriceIQ_Recommendations.csv",
            mime="text/csv",
            width="stretch"
        )

    st.caption(
        "Downloaded reports contain available business "
        "findings, model estimates and documented limitations."
    )

    st.divider()


# Remaining modules
else:
    st.title(page)
    st.info("This module is under development.")
