import streamlit as st

# Page configuration
st.set_page_config(
    page_title="PriceIQ | Pricing Analytics",
    page_icon="📊",
    layout="wide"
)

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

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", "Pending")
    col2.metric("Total Sales", "Pending")
    col3.metric("Average Price", "Pending")
    col4.metric("Causal Impact", "Pending")

    st.divider()

    st.subheader("Revenue Trend Analysis")
    st.info("Dataset integration coming next.")

else:
    st.title(page)
    st.info("This module is under development.")
