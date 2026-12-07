
import pandas as pd

def load_data(file_path):

    # Read Excel dataset
    df = pd.read_excel(file_path)

    print("Dataset loaded successfully!")

    # Display dataset information
    print("Dataset Shape:", df.shape)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nColumn Names:")
    print(df.columns.tolist())

    return df
