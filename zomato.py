import argparse
import os
import sys

import pandas as pd
import matplotlib.pyplot as plt


def load_data(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"CSV file not found: {file_path}")
    return pd.read_csv(file_path)


def summary_stats(df):
    if df.empty:
        return {
            "row_count": 0,
            "column_count": 0,
            "missing_values": {},
            "rating_mean": None,
            "rating_median": None,
            "cost_mean": None,
        }

    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "rating_mean": df["aggregate_rating"].mean(),
        "rating_median": df["aggregate_rating"].median(),
        "cost_mean": df["average_cost_for_two"].mean(),
    }


def top_cuisines(df, n=10):
    return (
        df["cuisines"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
        .value_counts()
        .head(n)
    )


def rating_distribution(df):
    return df["aggregate_rating"].value_counts().sort_index()


def average_cost_by_city(df, n=10):
    return (
        df.groupby("city")["average_cost_for_two"]
        .mean()
        .sort_values(ascending=False)
        .head(n)
    )


def plot_rating_distribution(distribution):
    distribution.plot(kind="bar", figsize=(8, 4))
    plt.title("Zomato Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


def plot_top_cuisines(cuisines):
    cuisines.plot(kind="barh", figsize=(8, 6))
    plt.title("Top Zomato Cuisines")
    plt.xlabel("Count")
    plt.ylabel("Cuisine")
    plt.tight_layout()
    plt.show()


def find_csv_path(provided_path=None):
    candidates = []
    if provided_path:
        candidates.append(provided_path)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(script_dir, "zomato.csv"))
    candidates.append(os.path.abspath("zomato.csv"))

    workspace_dir = os.path.dirname(script_dir)
    candidates.append(os.path.join(workspace_dir, "zomato.csv"))

    for path in candidates:
        if path and os.path.exists(path):
            return path
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Zomato data analysis")
    parser.add_argument(
        "--file", "-f", help="Path to zomato CSV file", default=None
    )
    args = parser.parse_args()

    file_path = find_csv_path(args.file)
    if not file_path:
        print("CSV file not found. Place zomato.csv in the script folder or pass --file path.")
        print("Tried paths:")
        print(" -", os.path.join(os.path.dirname(os.path.abspath(__file__)), "zomato.csv"))
        print(" -", os.path.abspath("zomato.csv"))
        print(" -", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "zomato.csv"))
        sys.exit(1)

    df = load_data(file_path)

    print("Summary statistics:", summary_stats(df))
    print("Top cuisines:", top_cuisines(df).to_dict())
    print("Rating distribution:", rating_distribution(df).to_dict())
    print("Average cost by city:", average_cost_by_city(df).to_dict())

    plot_rating_distribution(rating_distribution(df))
    plot_top_cuisines(top_cuisines(df))