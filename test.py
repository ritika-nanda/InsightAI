
from modules.data_loader import load_data
from modules.data_cleaning import clean_data
from modules.analytics import (
    calculate_kpis,
    top_products,
    country_revenue
)

# Load dataset
df = load_data("data/Online Retail.xlsx")

# Clean dataset
cleaned_df = clean_data(df)

# Calculate KPIs
calculate_kpis(cleaned_df)

# Analyze top products
top_products(cleaned_df)

# Analyze country revenue
country_revenue(cleaned_df)

