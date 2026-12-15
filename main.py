import sqlite3
import pandas as pd
from src.analysis import analyze_customers, analyze_orders, find_top_revenue_city, find_best_revenue_day, analyze_monthly_revenue, segment_customers, analyze_customer_segments
from src.database import execute_sql_file
from src.visualization import (plot_customers_per_city, plot_revenue_per_city, plot_revenue_per_day, plot_revenue_per_month, plot_revenue_per_segment, plot_revenue_per_segment)

# ==========================================
# 1. FUNKTIONEN
# ==========================================


# ==========================================
# 2. DATENBANKVERBINDUNG
# ==========================================

connection = None

try:
    connection = sqlite3.connect("data/shop.db")
    cursor = connection.cursor()

# ==========================================
# 3. TABELLEN ERSTELLEN UND DATEN EINFÜGEN
# ==========================================

    with open("sql/01_create_tables.sql", "r") as file:
        connection.executescript(file.read())

    with open("sql/02_insert_customers.sql", "r") as file:
        connection.executescript(file.read())

    with open("sql/05_create_orders.sql", "r") as file:
        connection.executescript(file.read())

    with open("sql/06_insert_orders.sql", "r") as file:
        connection.executescript(file.read())

    with open("sql/18_insert_test_customer.sql", "r") as file:
        connection.executescript(file.read())

    connection.commit()


    # ==========================================
    # 4. SQL-ABFRAGEN
    # ==========================================

    customers = execute_sql_file(
        cursor,
        "sql/04_customers_per_city.sql"
    )
    df = pd.DataFrame(
        customers,
        columns=["city", "customer_count"]
    )
    df, total_customers, top_city, cities_with_multiple_customers = analyze_customers(df)
    

    orders = execute_sql_file(
        cursor,
        "sql/07_orders_overview.sql"
    )

    print("\nAlle Bestellungen:")
    print(orders)

    customer_segmentation = execute_sql_file(
        cursor,
        "sql/16_customer_segmentation.sql"
    )

    customer_segmentation_df = pd.DataFrame(
        customer_segmentation,
        columns=["customer_name", "city", "order_count", "total_revenue"]
    )
    print("\nKundensegmentierung:")
    print(customer_segmentation_df)

    customer_segmentation_df = segment_customers(customer_segmentation_df)
    print("\nKundensegmente:")
    print(customer_segmentation_df)

    segment_counts, segment_revenue = analyze_customer_segments(
    customer_segmentation_df
    )

    print("\nKunden pro Segment:")
    print(segment_counts)
    
    print("\nUmsatz pro Segment:")
    print(segment_revenue)

    revenue_per_city = execute_sql_file(
        cursor,
        "sql/10_revenue_per_city.sql"
    )

    revenue_df = pd.DataFrame(
        revenue_per_city,
        columns=["city", "total_revenue"]
    )

    print("\nUmsatz pro Stadt:")
    print(revenue_df)

    top_revenue_city = find_top_revenue_city(revenue_df)
    print("\nStadt mit dem höchsten Umsatz:")
    print("Stadt:", top_revenue_city["city"])
    print("Umsatz:", top_revenue_city["total_revenue"], "€")

    orders_df = pd.DataFrame(
        orders,
        columns=["order_id", "customer_id", "amount", "order_date"]
    )

    revenue_per_day = execute_sql_file(
        cursor,
        "sql/15_revenue_per_day.sql"
    )
    revenue_per_day_df = pd.DataFrame(
        revenue_per_day,
        columns=["date", "total_revenue"]
    )
    print("\nUmsatz pro Tag:")
    print(revenue_per_day_df)

    revenue_per_day_df["date"] = pd.to_datetime(revenue_per_day_df["date"])
    revenue_per_day_df["month"] = revenue_per_day_df["date"].dt.month
    revenue_per_day_df["year"] = revenue_per_day_df["date"].dt.year
    
    monthly_revenue_df = analyze_monthly_revenue(revenue_per_day_df)
    
    print("\nUmsatz pro Monat:")
    print(monthly_revenue_df)

    best_revenue_day = find_best_revenue_day(revenue_per_day_df)
    print("\nTag mit dem höchsten Umsatz:")
    print("Datum:", best_revenue_day["date"])
    print("Umsatz:", best_revenue_day["total_revenue"], "€")

    print("\nAuswertung mit Pandas:")

    average_order_value, orders_median, orders_above_average = analyze_orders(orders_df)
    print("\nDurchschnittlicher Bestellwert:")
    print(f"{average_order_value:.2f} €")
    
    print(orders_above_average)

    print("\nMedian des Bestellwerts:")
    print(f"{orders_median:.2f} €")

    missing_customers = execute_sql_file(
        cursor,
        "sql/17_check_missing_customers.sql"
    )

    print("\nKunden ohne Stadt:")
    print(missing_customers)

    # ==========================================
    # 5. ERGEBNISSE AUSGEBEN
    # ==========================================

    print("\nGesamtzahl Kunden:", total_customers)

    print("\nStadt mit den meisten Kunden:")
    print(f"Stadt: {top_city['city']}")
    print(f"Kunden: {top_city['customer_count']}")

    print("\nStädte mit mehr als einem Kunden:")
    print(cities_with_multiple_customers)

    print("\nDataFrame mit Kundenanteil:")
    print(df)
    plot_customers_per_city(df)
    plot_revenue_per_city(revenue_df)
    plot_revenue_per_day(revenue_per_day_df)
    plot_revenue_per_month(monthly_revenue_df)
    plot_revenue_per_segment(customer_segmentation_df)
    plot_revenue_per_segment(customer_segmentation_df)

    
# ==========================================
# 6. VERBINDUNG SCHLIESSEN
# ==========================================


except sqlite3.Error as error:
    print("Datenbankfehler:", error)

finally:
    if connection:
        connection.close()
        print("Datenbankverbindung geschlossen.")
