import pandas as pd;
import numpy as np;


# load data 

def load_data(path):
    df = pd.read_csv("data/retail_sales_dataset.csv")
    print("Data Read Successfully!")
    print("Initial shape:", df.shape)
    return df

# Remove Duplicates

def remove_duplicate(df):
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]
    print("Duplicates =>", before - after)
    return df


# Handle Missing values

def handle_missing_value(df):
    print("Missing data", df.isnull().sum())

    # Fill numeric values
    colu_num = df.select_dtypes(include=np.number).columns
    for cols in colu_num:
        df[cols] = df[cols].fillna(df[cols].median())

    # Fill text values
    colu_text = df.select_dtypes(include=["object", "string"]).columns
    for col in colu_text:
        df[col] = df[col].fillna("Unknown")
    return df


# Fixing Incorrect values    
def fix_values(df):

    # Remove Negative Age
    if "Age" in df.columns:
        df = df[df["Age"] > 0]

    # Remove Negative Quantity
    if "Quantity" in df.columns:
        df = df[df["Quantity"] > 0]

    # Remove Negative Price per Unit
    if "Price per Unit" in df.columns:
        df = df[df["Price per Unit"] > 0]
    
    # Remove Negative Total Amount
    if "Total Amount" in df.columns:
        df = df[df["Total Amount"] > 0]
    
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df = df.dropna(subset=["Date"])

    return df


def save_data(df, path):
    df.to_csv(path, index=False)
    print("Saved Cleaned Data")


    
def main():
    df = load_data("data/retail_sales_dataset.csv")
    df = remove_duplicate(df)
    df = handle_missing_value(df)
    df = fix_values(df)
    save_data(df, "data/cleaned_dataset.csv")


if __name__ == "__main__":
    main()