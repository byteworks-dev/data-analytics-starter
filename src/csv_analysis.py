import pandas as pd

def load_sales_data():
    df = pd.read_csv("data/sales.csv")
    return df

def check_missing_values(df):
    missing_values = df.isnull().sum()
    return missing_values

def find_incomplete_orders(df):
    incomplete_orders = df[df.isnull().any(axis=1)]
    return incomplete_orders

def get_complete_orders(df):
    complete_orders = df.dropna()
    return complete_orders

def calculate_revenue(df):
    df = df.copy()
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df

def calculate_total_revenue(df):
    total_revenue = df["revenue"].sum()
    return total_revenue

def analyze_revenue_per_customer(df):
    revenue_per_customer = (
        df.groupby("customer")["revenue"].sum().reset_index().sort_values(by="revenue", ascending=False)
    )
    return revenue_per_customer

def find_top_customer(revenue_per_customer):
    top_customer = revenue_per_customer.loc[
        revenue_per_customer["revenue"].idxmax()
    ]
    return top_customer

def analyze_revenue_per_category(df):
    revenue_per_category = (
        df.groupby("category")["revenue"]
        .sum()
        .reset_index()
        .sort_values(by="revenue", ascending=False)
    )

    return revenue_per_category