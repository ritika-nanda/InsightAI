
import ollama
import pandas as pd


def answer_question(question, df):

    sales_df = df[df["IsSale"]].copy()

    total_revenue = sales_df["SalesRevenue"].sum()
    total_orders = sales_df["InvoiceNo"].nunique()
    total_customers = sales_df["CustomerID"].nunique()

    average_order_value = (
        total_revenue / total_orders if total_orders else 0
    )

    top_products = (
        sales_df.groupby("Description")["SalesRevenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    top_countries = (
        sales_df.groupby("Country")["SalesRevenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    monthly_revenue = (
        sales_df.groupby(
            sales_df["InvoiceDate"].dt.to_period("M")
        )["SalesRevenue"]
        .sum()
        .sort_index()
    )

    top_customers = (
        sales_df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["SalesRevenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    business_context = f"""
    RETAIL BUSINESS ANALYTICS REPORT

    Total Revenue: £{total_revenue:,.2f}
    Total Orders: {total_orders}
    Total Customers: {total_customers}
    Average Order Value: £{average_order_value:,.2f}

    TOP PRODUCTS:
    {top_products.to_string()}

    TOP COUNTRIES:
    {top_countries.to_string()}

    MONTHLY REVENUE:
    {monthly_revenue.to_string()}

    TOP CUSTOMERS:
    {top_customers.to_string()}
    """

    try:
        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are InsightAI, a business intelligence "
                        "assistant. Answer using only the supplied "
                        "business data. Explain business insights "
                        "clearly. Never invent figures. If the data "
                        "does not contain the answer, say so."
                    )
                },
                {
                    "role": "user",
                    "content": f"""
                    BUSINESS DATA:
                    {business_context}

                    USER QUESTION:
                    {question}
                    """
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:
        return f"AI response error: {str(e)}"
