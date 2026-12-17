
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
# Remaining modules
else:
    st.title(page)
    st.info("This module is under development.")
