import pandas as pd

def analyze_customers(df):
    df = df.copy()
    df["city"] = df["city"].fillna("Unbekannt")

    total_customers = df["customer_count"].sum()

    df["customer_percentage"] = (
        df["customer_count"] / total_customers * 100
        ).round(2)

    top_city = df.loc[df["customer_count"].idxmax()]

    cities_with_multiple_customers = df.loc[
        df["customer_count"] > 1
    ]

    return df, total_customers, top_city, cities_with_multiple_customers

def analyze_orders(orders_df):
    average_order_value = orders_df["amount"].mean()
    orders_median = orders_df["amount"].median()

    orders_above_average = orders_df[
        orders_df["amount"] > average_order_value
        ]
    return average_order_value, orders_median, orders_above_average

def find_top_revenue_city(revenue_df):
    return revenue_df.loc[
        revenue_df["total_revenue"].idxmax()
    ]


def find_best_revenue_day(revenue_per_day_df):
    return revenue_per_day_df.loc[
        revenue_per_day_df["total_revenue"].idxmax()
    ]

def analyze_monthly_revenue(revenue_per_day_df):
    monthly_revenue = revenue_per_day_df.groupby(
        ["year", "month"]
    )["total_revenue"].sum().reset_index()
    monthly_revenue["date"] = (
        monthly_revenue["year"].astype(str)
        + "-"
        + monthly_revenue["month"].astype(str)
        + "-01"
    )
    monthly_revenue["date"] = pd.to_datetime(monthly_revenue["date"])

    return monthly_revenue

def segment_customers(df):
    df = df.copy()

    df.loc[df["order_count"] == 0, "segment"] = "No Orders"

    df.loc[
        (df["order_count"] > 0) & (df["total_revenue"] >= 400),
        "segment"
    ] = "High Value"

    df.loc[
        (df["order_count"] > 0)
        & (df["total_revenue"] >= 250)
        & (df["total_revenue"] < 400),
        "segment"
    ] = "Medium Value"

    df.loc[
        (df["order_count"] > 0) & (df["total_revenue"] < 250),
        "segment"
    ] = "Low Value"

    return df


def analyze_customer_segments(df):
    segment_counts = df.groupby("segment").size()

    segment_revenue = (
        df.groupby("segment")["total_revenue"].sum()
    )
    return segment_counts, segment_revenue