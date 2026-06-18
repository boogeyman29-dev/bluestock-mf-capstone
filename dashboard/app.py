import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import os


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Mutual Fund Analytics Platform",
    layout="wide"
)


st.title("📊 Mutual Fund Analytics Platform")

st.write(
    "Bluestock Fintech Internship Project"
)


# -----------------------------
# Database Connection
# -----------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


DB_PATH = os.path.join(
    BASE_DIR,
    "data",
    "db",
    "bluestock_mf.db"
)


engine = create_engine(
    f"sqlite:///{DB_PATH}"
)



# -----------------------------
# Load Data
# -----------------------------

@st.cache_data
def load_data():

    dim_fund = pd.read_sql(
        "SELECT * FROM dim_fund",
        engine
    )


    performance = pd.read_sql(
        "SELECT * FROM fact_performance",
        engine
    )


    nav = pd.read_sql(
        "SELECT * FROM fact_nav",
        engine
    )


    aum = pd.read_sql(
        "SELECT * FROM fact_aum",
        engine
    )


    transactions = pd.read_sql(
        "SELECT * FROM fact_transactions",
        engine
    )


    return (
        dim_fund,
        performance,
        nav,
        aum,
        transactions
    )



dim_fund, performance, nav, aum, transactions = load_data()


# Debug columns

with st.expander("Database Columns"):

    st.write("dim_fund:", dim_fund.columns.tolist())

    st.write("performance:", performance.columns.tolist())

    st.write("nav:", nav.columns.tolist())

    st.write("aum:", aum.columns.tolist())

    st.write("transactions:", transactions.columns.tolist())



st.success(
    "Database connected successfully!"
)



# -----------------------------
# Overview
# -----------------------------

st.header("Database Overview")


c1,c2,c3,c4,c5 = st.columns(5)


c1.metric(
    "Funds",
    len(dim_fund)
)


c2.metric(
    "NAV Records",
    len(nav)
)


c3.metric(
    "Performance Records",
    len(performance)
)


c4.metric(
    "AUM Records",
    len(aum)
)


c5.metric(
    "Transactions",
    len(transactions)
)



# -----------------------------
# Filters
# -----------------------------

st.sidebar.header("Filters")


selected_category = st.sidebar.multiselect(
    "Select Category",
    dim_fund["category"].unique(),
    default=dim_fund["category"].unique()
)



selected_risk = st.sidebar.multiselect(
    "Select Risk Category",
    dim_fund["risk_category"].unique(),
    default=dim_fund["risk_category"].unique()
)



filtered_funds = dim_fund[
    (dim_fund["category"].isin(selected_category))
    &
    (dim_fund["risk_category"].isin(selected_risk))
]



# -----------------------------
# Performance Analytics
# -----------------------------

st.header("📈 Performance Analytics")


top_perf = performance.sort_values(
    by="return_5yr_pct",
    ascending=False
).head(10)



fig1 = px.bar(
    top_perf,
    x="scheme_name",
    y="return_5yr_pct",
    title="Top 10 Funds by 5 Year Return"
)


st.plotly_chart(
    fig1,
    use_container_width=True
)

# -----------------------------
# Fund Ranking
# -----------------------------

st.header("🏆 Fund Ranking")


ranking = (
    performance
    .sort_values(
        "return_5yr_pct",
        ascending=False
    )
    [["scheme_name",
      "fund_house",
      "return_5yr_pct",
      "sharpe_ratio",
      "risk_grade"]]
    .head(10)
)


st.dataframe(
    ranking,
    use_container_width=True
)

# -----------------------------
# Risk Distribution
# -----------------------------

st.header("⚠️ Risk Distribution")


risk_summary = (
    dim_fund
    .groupby("risk_category")
    .size()
    .reset_index(name="count")
)


fig8 = px.pie(
    risk_summary,
    names="risk_category",
    values="count",
    title="Funds by Risk Category"
)


st.plotly_chart(
    fig8,
    use_container_width=True
)



# -----------------------------
# Category Analysis
# -----------------------------

st.header("📊 Category Performance")


category_perf = (
    performance
    .groupby("category")
    ["return_5yr_pct"]
    .mean()
    .reset_index()
)



fig2 = px.bar(
    category_perf,
    x="category",
    y="return_5yr_pct",
    title="Average 5 Year Return by Category"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



# -----------------------------
# AUM Analysis
# -----------------------------

st.header("💰 AUM Analytics")



aum_summary = (
    aum
    .groupby("fund_house")
    ["aum_crore"]
    .sum()
    .reset_index()
    .sort_values(
        "aum_crore",
        ascending=False
    )
)



fig3 = px.bar(
    aum_summary,
    x="fund_house",
    y="aum_crore",
    title="Total AUM by Fund House"
)



st.plotly_chart(
    fig3,
    use_container_width=True
)



largest = aum_summary.iloc[0]


st.success(
    f"Largest AMC: {largest['fund_house']} | AUM ₹{largest['aum_crore']:,} crore"
)
st.header("🏦 AMC Insights")


top_amc = (
    aum_summary
    .iloc[0]
)


st.info(
    f"""
    Largest Asset Management Company:

    {top_amc['fund_house']}

    Total AUM:

    ₹{top_amc['aum_crore']:,.0f} crore
    """
)

# -----------------------------
# Transaction Analytics
# -----------------------------

st.header("💳 Transaction Analytics")


# KPI Cards

t1, t2, t3 = st.columns(3)


t1.metric(
    "Total Transactions",
    len(transactions)
)


total_amount = transactions["amount_inr"].sum()


t2.metric(
    "Total Investment Amount",
    f"₹{total_amount:,.0f}"
)


unique_investors = transactions["investor_id"].nunique()


t3.metric(
    "Unique Investors",
    unique_investors
)



# Transaction Type Analysis

st.subheader("Transaction Volume by Type")


transaction_summary = (
    transactions
    .groupby("transaction_type")
    .size()
    .reset_index(name="count")
)



fig5 = px.bar(
    transaction_summary,
    x="transaction_type",
    y="count",
    title="Number of Transactions by Type"
)


st.plotly_chart(
    fig5,
    use_container_width=True
)



# Investment Amount Distribution

st.subheader("Investment Amount by Transaction Type")


amount_summary = (
    transactions
    .groupby("transaction_type")
    ["amount_inr"]
    .sum()
    .reset_index()
)



fig6 = px.pie(
    amount_summary,
    names="transaction_type",
    values="amount_inr",
    title="Investment Distribution"
)


st.plotly_chart(
    fig6,
    use_container_width=True
)



# Investor Geography

st.subheader("Top Investor Cities")


city_summary = (
    transactions
    .groupby("city")
    ["amount_inr"]
    .sum()
    .reset_index()
    .sort_values(
        "amount_inr",
        ascending=False
    )
    .head(10)
)



fig7 = px.bar(
    city_summary,
    x="city",
    y="amount_inr",
    title="Top 10 Cities by Investment Amount"
)


st.plotly_chart(
    fig7,
    use_container_width=True
)

# -----------------------------
# NAV Trend Analysis
# -----------------------------

st.header("📈 NAV Trend Analysis")



nav_analysis = nav.merge(
    dim_fund,
    on="amfi_code",
    how="left"
)



selected_fund = st.selectbox(
    "Select Fund",
    nav_analysis["scheme_name"].dropna().unique()
)



nav_filtered = nav_analysis[
    nav_analysis["scheme_name"] == selected_fund
]



fig4 = px.line(
    nav_filtered,
    x="date",
    y="nav",
    title=f"NAV Trend - {selected_fund}"
)



st.plotly_chart(
    fig4,
    use_container_width=True
)



# -----------------------------
# Fund Explorer
# -----------------------------

st.header("🔎 Fund Explorer")



fund_house_filter = st.selectbox(
    "Select Fund House",
    ["All"] + sorted(dim_fund["fund_house"].unique())
)



fund_data = filtered_funds.copy()



if fund_house_filter != "All":

    fund_data = fund_data[
        fund_data["fund_house"] == fund_house_filter
    ]



st.dataframe(
    fund_data[
        [
            "fund_house",
            "scheme_name",
            "category",
            "risk_category",
            "expense_ratio_pct"
        ]
    ],
    use_container_width=True
)

# -----------------------------
# Investor Insights
# -----------------------------

st.header("💡 Investor Insights")


# KPI calculations


best_fund = performance.loc[
    performance["return_5yr_pct"].idxmax()
]


avg_return = performance[
    "return_5yr_pct"
].mean()



highest_aum = aum_summary.iloc[0]



high_risk_count = dim_fund[
    dim_fund["risk_category"]
    .str.contains(
        "High",
        case=False,
        na=False
    )
].shape[0]



# KPI Cards


k1,k2,k3,k4 = st.columns(4)



k1.metric(
    "Best 5Y Performing Fund",
    best_fund["scheme_name"],
    f"{best_fund['return_5yr_pct']}%"
)



k2.metric(
    "Average 5Y Return",
    f"{avg_return:.2f}%"
)



k3.metric(
    "Largest AMC by AUM",
    highest_aum["fund_house"],
    f"₹{highest_aum['aum_crore']:,} Cr"
)



k4.metric(
    "High Risk Funds",
    high_risk_count
)



# -----------------------------
# Investor Summary
# -----------------------------


st.subheader("📌 Investor Summary")


st.write(
    f"""
    - The highest 5 year performing fund is **{best_fund['scheme_name']}**
      with a return of **{best_fund['return_5yr_pct']}%**.

    - Average category performance across available funds is
      **{avg_return:.2f}%**.

    - The largest asset managing company is
      **{highest_aum['fund_house']}**
      managing approximately ₹{highest_aum['aum_crore']:,} crore.

    - Total high risk schemes available:
      **{high_risk_count}**
    """
)