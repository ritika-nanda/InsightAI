
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.data_loader import load_data
from modules.data_cleaning import clean_data
from chatbot import answer_question


# PAGE CONFIGURATION
st.set_page_config(
    page_title="InsightAI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 InsightAI")
st.subheader("LLM-Powered Business Intelligence & Data Analytics Assistant")

st.caption(
    "Interactive retail analytics powered by Python, "
    "Streamlit, Plotly and Llama 3.2."
)


# LOAD DATA
@st.cache_data
def get_data():
    df = load_data("data/Online Retail.xlsx")
    return clean_data(df)


df = get_data()

sales_df = df[df["IsSale"]].copy()


# SIDEBAR FILTER
st.sidebar.header("Dashboard Filters")

countries = [
    "All"
] + sorted(sales_df["Country"].dropna().unique().tolist())

selected_country = st.sidebar.selectbox(
    "Select Country",
    countries
)

if selected_country != "All":
    sales_df = sales_df[
        sales_df["Country"] == selected_country
    ]


# BUSINESS KPIs
total_revenue = sales_df["SalesRevenue"].sum()
total_orders = sales_df["InvoiceNo"].nunique()
total_customers = sales_df["CustomerID"].nunique()

average_order_value = (
    total_revenue / total_orders if total_orders else 0
)

st.markdown("## 📈 Business Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Average Order Value",
    f"£{average_order_value:,.2f}"
)


# MONTHLY REVENUE
st.markdown("---")
st.subheader("📅 Monthly Sales Trend")

monthly_sales = (
    sales_df.set_index("InvoiceDate")
    .resample("MS")["SalesRevenue"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    monthly_sales,
    x="InvoiceDate",
    y="SalesRevenue",
    title="Monthly Revenue Trend",
    markers=True
)

st.plotly_chart(fig1, use_container_width=True)


# TOP PRODUCTS
st.markdown("---")
st.subheader("🏆 Top 10 Products")

product_sales = (
    sales_df.groupby("Description")["SalesRevenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig2 = px.bar(
    product_sales,
    x="SalesRevenue",
    y="Description",
    orientation="h",
    title="Top Products by Revenue"
)

fig2.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig2, use_container_width=True)


# COUNTRY REVENUE
st.markdown("---")
st.subheader("🌍 Country-wise Revenue")

country_sales = (
    sales_df.groupby("Country")["SalesRevenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    country_sales,
    x="Country",
    y="SalesRevenue",
    title="Top 10 Countries by Revenue"
)

st.plotly_chart(fig3, use_container_width=True)


# CUSTOMER REVENUE
st.markdown("---")
st.subheader("👥 Customer Revenue Analysis")

customer_revenue = (
    sales_df.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["SalesRevenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

customer_revenue["CustomerID"] = (
    customer_revenue["CustomerID"].astype(str)
)

fig4 = px.bar(
    customer_revenue,
    x="CustomerID",
    y="SalesRevenue",
    title="Top 10 Customers by Revenue"
)

st.plotly_chart(fig4, use_container_width=True)


# GENAI CHATBOT
st.markdown("---")
st.header("🤖 Ask InsightAI")

st.write(
    "Ask questions about revenue, customers, products, "
    "countries and monthly business performance."
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_question = st.chat_input(
    "Ask something about your business..."
)

if user_question:

    with st.spinner("InsightAI is analyzing your business data..."):

        response = answer_question(user_question, df)

    st.session_state.chat_history.append(
        {
            "question": user_question,
            "answer": response
        }
    )

for chat in st.session_state.chat_history:

    with st.chat_message("user"):
        st.write(chat["question"])

    with st.chat_message("assistant"):
        st.write(chat["answer"])


# FOOTER
st.markdown("---")

st.caption(
    "InsightAI | Built with Python, Pandas, Streamlit, "
    "Plotly, Ollama and Llama 3.2"
)
