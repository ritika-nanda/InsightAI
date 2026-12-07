
import pandas as pd

def clean_data(df):

    # Create an independent copy
    df = df.drop_duplicates().copy()

    # Convert date column
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    # Handle missing descriptions
    df["Description"] = df["Description"].fillna("Unknown")

    # Calculate transaction revenue
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # Identify cancelled invoices
    df["IsCancelled"] = (
        df["InvoiceNo"].astype(str).str.startswith("C")
    )

    # Identify product returns
    df["IsReturn"] = df["Quantity"] < 0

    # Identify valid positive sales
    df["IsSale"] = (
        (~df["IsCancelled"]) &
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    )

    # Separate sales and returns
    df["SalesRevenue"] = df["Revenue"].where(
        df["IsSale"], 0
    )

    df["ReturnValue"] = (
        -df["Revenue"].where(df["IsReturn"], 0)
    )

    print("Advanced data cleaning completed!")

    print("Total records:", len(df))
    print("Cancelled invoices:", df["IsCancelled"].sum())
    print("Return records:", df["IsReturn"].sum())
    print("Valid sales records:", df["IsSale"].sum())

    return df



