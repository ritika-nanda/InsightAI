
def calculate_kpis(df):

    sales_df = df[df["IsSale"]]

    total_revenue = sales_df["SalesRevenue"].sum()

    total_orders = sales_df["InvoiceNo"].nunique()

    total_customers = sales_df["CustomerID"].nunique()

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    total_returns = df["ReturnValue"].sum()

    net_revenue = total_revenue - total_returns

    print("\n----- BUSINESS KPIs -----")

    print("Total Sales Revenue:", round(total_revenue, 2))
    print("Total Orders:", total_orders)
    print("Total Customers:", total_customers)
    print("Average Order Value:", round(average_order_value, 2))
    print("Return Value:", round(total_returns, 2))
    print("Net Revenue:", round(net_revenue, 2))


def top_products(df):

    sales_df = df[df["IsSale"]]

    products = (
        sales_df.groupby("Description")["SalesRevenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\n----- TOP 10 PRODUCTS -----")
    print(products)


def country_revenue(df):

    sales_df = df[df["IsSale"]]

    countries = (
        sales_df.groupby("Country")["SalesRevenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\n----- TOP 10 COUNTRIES -----")
    print(countries)
