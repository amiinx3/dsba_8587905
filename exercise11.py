# ...existing code...
import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt  # added for plotting
#test

def generate_sales_df(n=200, seed=42):
    np.random.seed(seed)
    random.seed(seed)

    # simple name pools (no external deps)
    first_names = [
        "Alex", "Sam", "Jordan", "Taylor", "Morgan", "Casey", "Jamie", "Riley",
        "Robin", "Cameron", "Drew", "Pat", "Lee", "Chris", "Devin", "Skyler",
        "Quinn", "Reese", "Avery", "Blake"
    ]
    last_names = [
        "Smith", "Johnson", "Brown", "Taylor", "Anderson", "Thomas", "Jackson",
        "White", "Harris", "Martin", "Thompson", "Garcia", "Martinez",
        "Robinson", "Clark", "Rodriguez", "Lewis", "Lee", "Walker", "Hall"
    ]

    clients = [
        f"{random.choice(first_names)} {random.choice(last_names)}"
        for _ in range(n)
    ]

    cities = [
        "New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia",
        "San Antonio", "San Diego", "Dallas", "San Jose", "Austin", "Jacksonville",
        "Fort Worth", "Columbus", "San Francisco"
    ]
    city_choices = np.random.choice(cities, size=n)

    goods_sold = np.random.randint(1, 201, size=n)  # quantities 1..200

    # random dates between 2015-01-01 and 2024-12-31
    start = datetime(2015, 1, 1)
    end = datetime(2024, 12, 31)
    total_days = (end - start).days
    random_days = np.random.randint(0, total_days + 1, size=n)
    sell_dates = [start + timedelta(days=int(d)) for d in random_days]

    df = pd.DataFrame({
        "client": clients,
        "city": city_choices,
        "goods_sold": goods_sold,
        "sell_date": pd.to_datetime(sell_dates)
    })

    return df


def main(output_path="sales_data.csv"):
    # If file exists, read it; otherwise generate and save, then read back.
    if os.path.exists(output_path):
        df = pd.read_csv(output_path, parse_dates=["sell_date"])
        print(f"Read existing file: {output_path} ({len(df)} rows)")
    else:
        df = generate_sales_df(n=200, seed=123)
        df.to_csv(output_path, index=False)
        print(f"Generated and saved {len(df)} rows to {output_path}")

    # Basic info
    print(df.info())

    # Summary statistics for numeric columns
    print("\nSummary statistics (goods_sold):")
    print(df["goods_sold"].describe())
    print("median:", df["goods_sold"].median())
    print("min:", df["goods_sold"].min())
    print("max:", df["goods_sold"].max())

    # Sales per year
    df["year"] = df["sell_date"].dt.year
    sales_per_year = df.groupby("year")["goods_sold"].sum().sort_index()
    print("\nTotal goods_sold per year:")
    print(sales_per_year)

    # Visualization directory
    out_dir = os.path.dirname(output_path) or "."
    hist_path = os.path.join(out_dir, "goods_sold_hist.png")
    bar_path = os.path.join(out_dir, "sales_per_year.png")

    # Histogram of goods_sold
    plt.figure(figsize=(8, 5))
    plt.hist(df["goods_sold"], bins=20, color="C0", edgecolor="black")
    plt.title("Distribution of goods_sold")
    plt.xlabel("goods_sold")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(hist_path)
    print(f"Saved histogram to {hist_path}")
    try:
        plt.show()
    except Exception:
        pass
    plt.close()

    # Bar plot: total sales per year
    plt.figure(figsize=(8, 5))
    sales_per_year.plot(kind="bar", color="C1")
    plt.title("Total goods_sold per year")
    plt.xlabel("Year")
    plt.ylabel("Total goods_sold")
    plt.tight_layout()
    plt.savefig(bar_path)
    print(f"Saved bar plot to {bar_path}")
    try:
        plt.show()
    except Exception:
        pass
    plt.close()

    # print a few rows for quick inspection
    pd.set_option("display.max_rows", 20)
    print("\nSample rows:")
    print(df.head(20))


if __name__ == "__main__":
    main()
# ...existing code...