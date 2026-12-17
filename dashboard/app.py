
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="PriceIQ | Pricing Analytics",
    page_icon="📊",
    layout="wide"
)

# Dataset path
DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "Cleaned_Algorithmic_Pricing_Dataset.xlsx"
)

# Load and cache dataset
@st.cache_data
def load_data():
    df = pd.read_excel(
        DATA_PATH,
        sheet_name="Cleaned Dataset"
    )

    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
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
    synthetic_df = pd.read_csv(SYNTHETIC_PATH)

    synthetic_df["Date"] = pd.to_datetime(
        synthetic_df["Date"],
        errors="coerce"
    )

    synthetic_df = synthetic_df.sort_values(
        "Date"
    ).reset_index(drop=True)

    return synthetic_df

# Sidebar navigation
st.sidebar.title("📊 PriceIQ")
st.sidebar.caption("Algorithmic Pricing Engine")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Dataset",
        "Causal Analysis",
        "Synthetic Control",
        "Pricing Simulator",
        "Model Validation",
        "Final Report"
    ]
)

st.sidebar.divider()
st.sidebar.success("Dataset Connected")
st.sidebar.write("Group 12")
st.sidebar.caption("Zaalima Development")

# Overview page
if page == "Overview":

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

    filtered_df = df[
        df["Market_Name"].isin(selected_markets)
        & df["Product_Name"].isin(selected_products)
    ].copy()

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

        filtered_df = filtered_df[
            filtered_df["Date"].dt.date.between(
                start_date, end_date
            )
        ]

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
        "Average Price",
        f"₹{average_price:,.2f}"
        if pd.notna(average_price) else "N/A"
    )

    col4.metric("Causal Impact", "Pending")

    st.caption(
        "KPIs use available values. Missing revenue "
        "and sales values are excluded from totals."
    )

    st.divider()

    # Revenue trend
    st.subheader("Revenue Trend Analysis")

    revenue_trend = (
      filtered_df.dropna(subset=["Date", "Revenue"])
        .groupby("Date", as_index=False)["Revenue"]
        .sum()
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

    st.plotly_chart(fig, use_container_width=True)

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
        .sum()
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

    st.plotly_chart(product_fig, width="stretch")

# Dataset page
    # Market-wise revenue analysis
    st.divider()

    st.subheader("Market-wise Revenue Analysis")

    market_revenue = (
        filtered_df.dropna(subset=["Revenue"])
        .groupby("Market_Name", as_index=False)["Revenue"]
        .sum()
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

    st.plotly_chart(market_fig, width="stretch")
elif page == "Dataset":

    st.title("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", f"{len(df):,}")
    col2.metric("Total Columns", len(df.columns))
    col3.metric("Markets", df["Market_Name"].nunique())

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True
    )

    st.subheader("Data Quality Report")

    missing_values = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(
        missing_values,
        use_container_width=True
    )

    st.warning(
        "Some fields contain missing values. "
        "Intervention dates may be absent for "
        "control markets."
    )
# Synthetic Control page
elif page == "Synthetic Control":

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
        width="stretch"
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
        width="stretch"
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
        width="stretch"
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
        width="stretch"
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
        width="stretch"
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
# Remaining modules
else:
    st.title(page)
    st.info("This module is under development.")
