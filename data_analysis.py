

 import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3


def load_sales_data():

    conn = sqlite3.connect("store.db")

    query = """
        SELECT
            products.name,
            products.category,
            sales.quantity,
            sales.total,
            sales.sale_date
        FROM sales
        JOIN products
        ON sales.product_id = products.id
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df


def analyze_sales():

    df = load_sales_data()

    if df.empty:
        print("No sales data available")
        return

    df["sale_date"] = pd.to_datetime(df["sale_date"])

    print("\nSales Summary")

    print(df.describe())

    print("\nTotal Revenue:")

    print(df["total"].sum())

    print("\nCategory-wise Sales:")

    print(df.groupby("category")["total"].sum())

    print("\nBest Selling Products:")

    print(
        df.groupby("name")["quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    # Sales visualization

    plt.figure(figsize=(10, 5))

    sns.barplot(
        data=df,
        x="category",
        y="total",
        estimator=sum
    )

    plt.title("Category-wise Sales Analysis")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    analyze_sales()