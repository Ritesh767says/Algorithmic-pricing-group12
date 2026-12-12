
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

    # Calculate KPI values
    total_revenue = df["Revenue"].sum()
    total_sales = df["Units_Sold"].sum()
    average_price = df["Selling_Price"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"₹{total_revenue / 10000000:,.2f} Cr"
    )

    col2.metric(
        "Total Units Sold",
        f"{total_sales:,.0f}"
    )

    col3.metric(
        "Average Price",
        f"₹{average_price:,.2f}"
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
        df.dropna(subset=["Date", "Revenue"])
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

# Dataset page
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

# Remaining modules
else:
    st.title(page)
    st.info("This module is under development.")
