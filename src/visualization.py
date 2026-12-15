import matplotlib.pyplot as plt

def plot_customers_per_city(df):
    df = df.sort_values(by="customer_count", ascending=False)
    plt.bar(
        df["city"],
        df["customer_count"],
        color="skyblue"
    )

    for index, value in enumerate(df["customer_count"]):
        plt.text(
            index,
            value,
            str(value),
            ha="center",
            va="bottom"
        )

    plt.title("Kunden pro Stadt")
    plt.xlabel("Stadt")
    plt.ylabel("Anzahl Kunden")

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig("data/customers_per_city.png")
    plt.show()


def plot_revenue_per_city(df):
    df = df.sort_values(
        by="total_revenue",
        ascending=False
    )

    plt.bar(
        df["city"],
        df["total_revenue"],
        color="lightgreen"
    )

    for index, value in enumerate(df["total_revenue"]):
        plt.text(
            index,
            value,
            str(value),
            ha="center",
            va="bottom"
        )
    plt.title("Umsatz pro Stadt")
    plt.xlabel("Stadt")
    plt.ylabel("Umsatz in Euro")

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("data/revenue_per_city.png")
    plt.show()


def plot_revenue_per_day(df):
    plt.plot(
        df["date"],
        df["total_revenue"],
        marker="o"
    )

    plt.title("Umsatzentwicklung pro Tag")
    plt.xlabel("Datum")
    plt.ylabel("Umsatz in Euro")

    plt.grid(alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("data/revenue_per_day.png")
    plt.show()

def plot_revenue_per_month(df):
    plt.bar(
        df["date"],
        df["total_revenue"],
        color="steelblue"
    )

    plt.title("Umsatz pro Monat")
    plt.xlabel("Monat")
    plt.ylabel("Umsatz in Euro")

    plt.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("data/revenue_per_month.png")
    plt.show()


def plot_revenue_per_segment(df):
    segment_revenue = df.groupby("segment")["total_revenue"].sum()

    plt.bar(segment_revenue.index, segment_revenue.values)

    plt.title("Umsatz pro Kundensegment")
    plt.xlabel("Kundensegment")
    plt.ylabel("Umsatz in Euro")
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("data/revenue_per_segment.png")
    plt.show()


def plot_revenue_per_segment(df):
    segment_revenue = df.groupby("segment")["total_revenue"].sum()

    plt.bar(segment_revenue.index, segment_revenue.values)

    plt.title("Umsatz pro Kundensegment")
    plt.xlabel("Kundensegment")
    plt.ylabel("Umsatz in Euro")

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig("data/revenue_per_segment.png")
    plt.show()