import pandas as pd
import numpy as np
import math
import statistics


# Standalone helper functions: discounted price, safe conversion, stats.

def calculate_discounted_price(price, discount):
    """Return price minus discount, floored at 0."""
    try:
        price = float(price)
        discount = float(discount)
    except (TypeError, ValueError):
        return 0.0

    return round(max(price - discount, 0.0), 2)


def safe_numeric_conversion(value, default=0.0):
    """Convert value to float; return default if invalid or 'N/A'."""
    try:
        if value is None or (isinstance(value, str) and value.strip().upper() in ("N/A", "")):
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def compute_summary_statistics(values):
    """Return mean/median/stdev/min/max for a list of numbers."""
    values = [v for v in values if v is not None]

    if not values:
        return {"mean": 0, "median": 0, "stdev": 0, "min": 0, "max": 0}

    return {
        "mean": round(statistics.mean(values), 2),
        "median": round(statistics.median(values), 2),
        "stdev": round(statistics.stdev(values), 2) if len(values) > 1 else 0,
        "min": math.floor(min(values)),
        "max": math.ceil(max(values)),
    }


class DataProcessor:

    def __init__(self):
        self.df = None
        self.product_dict = {}
        self.category_count = {}
        self.category_prices = {}

        # True if the source site actually provides real Reviews/Discount
        # data (vs. placeholder "N/A"). Used to adapt Hot_Pick/Revenue logic.
        self.reviews_available = False
        self.discount_available = False

    def load_data(self):
        self.df = pd.read_csv("raw_products.csv")

        print("=" * 60)
        print("CSV LOADED SUCCESSFULLY")
        print("=" * 60)

        print(f"Total Records : {len(self.df)}")
        print(f"Total Columns : {len(self.df.columns)}")

        print("\nFirst 5 Records:")
        print(self.df.head())

    def check_data_availability(self):
        """Detect if Reviews/Discount are real data or 'N/A' placeholders."""
        print("\n" + "=" * 60)
        print("DATA AVAILABILITY CHECK")
        print("=" * 60)

        reviews_raw = self.df["Number of Reviews"].astype(str).str.strip()
        discount_raw = self.df["Discount"].astype(str).str.strip()

        self.reviews_available = not reviews_raw.isin(["N/A", "nan", ""]).all()
        self.discount_available = not discount_raw.isin(["N/A", "nan", ""]).all()

        if not self.reviews_available:
            print(
                "WARNING: 'Number of Reviews' not provided by source. "
                "Estimated_Revenue will be 0; Hot_Pick uses a "
                "rating+price fallback rule instead."
            )
        else:
            print("'Number of Reviews' data available.")

        if not self.discount_available:
            print(
                "WARNING: 'Discount' not provided by source. "
                "Final_Price_INR == Price_INR; combined-condition list "
                "will be empty."
            )
        else:
            print("'Discount' data available.")

    def clean_data(self):
        print("\n" + "=" * 60)
        print("DATA CLEANING")
        print("=" * 60)

        print("\nInitial Shape:", self.df.shape)
        print("\nMissing Values:")
        print(self.df.isnull().sum())

        self.df.replace(r"^\s*$", pd.NA, regex=True, inplace=True)
        self.df.replace("N/A", pd.NA, inplace=True)

        before = len(self.df)
        self.df.drop_duplicates(inplace=True)
        after = len(self.df)
        print(f"\nDuplicates Removed : {before - after}")

        text_columns = [
            "Product ID",
            "Product Name",
            "Category",
            "Availability",
            "Product URL"
        ]

        for column in text_columns:
            self.df[column] = self.df[column].astype(str).str.strip()

        # Title Case cleaning
        self.df["Product Name"] = self.df["Product Name"].str.title()
        self.df["Category"] = self.df["Category"].str.title()

        self.df["Price"] = (
            self.df["Price"]
            .astype(str)
            .str.replace(r"[^\d.]", "", regex=True)
            .astype(float)
        )

        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }
        self.df["Rating"] = self.df["Rating"].map(rating_map)

        # Not provided by source; kept as 0 rather than invented.
        self.df["Discount"] = self.df["Discount"].fillna(0)
        self.df["Number of Reviews"] = self.df["Number of Reviews"].fillna(0)

        self.df["Discount"] = self.df["Discount"].astype(float)
        self.df["Number of Reviews"] = self.df["Number of Reviews"].astype(int)
        self.df["Rating"] = self.df["Rating"].astype(float)

        print("\nData Cleaning Completed!")

    def add_new_columns(self):
        print("\n" + "=" * 60)
        print("FEATURE ENGINEERING")
        print("=" * 60)

        GBP_TO_INR = 127.744

        self.df["Price_INR"] = (self.df["Price"] * GBP_TO_INR).round(2)
        print("\nGBP to INR Conversion Completed!")

        self.df["Final_Price_INR"] = (self.df["Price_INR"] - self.df["Discount"]).round(2)

        if not self.discount_available:
            print(
                "Final_Price_INR == Price_INR for all rows "
                "(Discount data unavailable from source)."
            )

        def get_price_band(price):
            if price < 2500:
                return "Low"
            elif price < 5000:
                return "Medium"
            else:
                return "High"

        self.df["Price_Band"] = self.df["Price_INR"].apply(get_price_band)

        def get_rating_level(rating):
            if rating >= 4.5:
                return "Excellent"
            elif rating >= 4:
                return "Good"
            elif rating >= 3:
                return "Average"
            else:
                return "Poor"

        self.df["Rating_Level"] = self.df["Rating"].apply(get_rating_level)

        min_price = self.df["Price_INR"].min()
        max_price = self.df["Price_INR"].max()

        self.df["Price_Normalized"] = (
            (self.df["Price_INR"] - min_price) / (max_price - min_price)
        ).round(4)

        print("\nPrice Normalization Completed!")

        # Hot_Pick: spec rule (rating>=4 AND reviews>average) if reviews
        # data is real; else fallback to rating+price rule.
        if self.reviews_available:
            average_reviews = self.df["Number of Reviews"].mean()

            self.df["Hot_Pick"] = (
                (
                    (self.df["Rating"] >= 4) &
                    (self.df["Number of Reviews"] > average_reviews)
                ).astype(int)
            )

            print("Hot_Pick rule used : Rating >= 4 AND Reviews > average")
        else:
            median_price = self.df["Price_INR"].median()

            self.df["Hot_Pick"] = (
                (
                    (self.df["Rating"] >= 4) &
                    (self.df["Price_INR"] <= median_price)
                ).astype(int)
            )

            print("Hot_Pick rule used : Rating >= 4 AND Price <= median (fallback)")

        print(f"Hot Picks Identified : {self.df['Hot_Pick'].sum()}")

        high_rated = [
            name
            for name, rating in zip(self.df["Product Name"], self.df["Rating"])
            if rating >= 4
        ]
        print(f"High Rated Products (List Comprehension): {len(high_rated)}")

        self.df["Average_Score"] = (self.df["Rating"] + self.df["Price_Normalized"]).round(2)

        average_reviews = self.df["Number of Reviews"].mean()
        print(f"Average Reviews : {average_reviews:.2f}")

        self.df["Estimated_Revenue"] = (
            self.df["Final_Price_INR"] * self.df["Number of Reviews"]
        ).round(2)

        total_revenue = self.df["Estimated_Revenue"].sum()
        self.df["Total_Estimated_Revenue"] = round(total_revenue, 2)

        if not self.reviews_available:
            print("NOTE: Revenue columns are 0 — 'Number of Reviews' unavailable from source.")

        print(f"Total Estimated Revenue : ₹{total_revenue:,.2f}")

        print("\nNew Columns Added:")
        new_columns = [
            "Price_INR", "Final_Price_INR", "Price_Band", "Rating_Level",
            "Price_Normalized", "Hot_Pick", "Average_Score",
            "Estimated_Revenue", "Total_Estimated_Revenue"
        ]
        print(self.df[new_columns].head())
        print("\nFeature Engineering Completed!")

    def create_product_dict(self):
        print("\n" + "=" * 60)
        print("PRODUCT DICTIONARY")
        print("=" * 60)

        # {product_id: (name, category, price, rating)}
        self.product_dict = {
            row["Product ID"]: (
                row["Product Name"],
                row["Category"],
                row["Price_INR"],
                row["Rating"]
            )
            for _, row in self.df.iterrows()
        }

        print(f"Total products in dictionary: {len(self.product_dict)}")
        print("\nSample (first 3):")
        for i, (pid, data) in enumerate(self.product_dict.items()):
            if i >= 3:
                break
            print(f"{pid} → {data}")

    def create_category_dicts(self):
        print("\n" + "=" * 60)
        print("CATEGORY DICTIONARIES")
        print("=" * 60)

        self.category_count = {}
        self.category_prices = {}

        for _, row in self.df.iterrows():
            cat = row["Category"]
            price = row["Price_INR"]

            if cat in self.category_count:
                self.category_count[cat] += 1
            else:
                self.category_count[cat] = 1

            if cat in self.category_prices:
                self.category_prices[cat].append(price)
            else:
                self.category_prices[cat] = [price]

        print("\nCategory Count (Top 5):")
        for i, (cat, count) in enumerate(self.category_count.items()):
            if i >= 5:
                break
            print(f"{cat}: {count}")

        print("\nCategory Prices (Sample):")
        for i, (cat, prices) in enumerate(self.category_prices.items()):
            if i >= 3:
                break
            print(f"{cat}: {prices[:3]}...")

    def advanced_text_and_stats(self):
        print("\n" + "=" * 60)
        print("TEXT CLEANING + MATH/STATISTICS")
        print("=" * 60)

        print("Product names & Categories are in Title Case")

        prices = self.df["Price_INR"].tolist()

        mean_price = statistics.mean(prices)
        std_price = statistics.stdev(prices)
        rounded_mean = math.ceil(mean_price)

        print(f"Mean Price (statistics) : ₹{mean_price:.2f}")
        print(f"Std Dev (statistics)    : ₹{std_price:.2f}")
        print(f"Ceil of Mean (math)     : ₹{rounded_mean}")

        # Demonstrate the standalone helper functions above.
        sample_row = self.df.iloc[0]

        sample_discounted = calculate_discounted_price(
            sample_row["Price_INR"], sample_row["Discount"]
        )
        print(
            f"\nExample discounted price (function call) : "
            f"₹{sample_discounted:.2f} "
            f"(Price ₹{sample_row['Price_INR']:.2f} - Discount ₹{sample_row['Discount']:.2f})"
        )

        safe_test_values = ["199.99", "N/A", None, "abc", 250]
        safe_converted = [safe_numeric_conversion(v) for v in safe_test_values]
        print(f"safe_numeric_conversion() test  : {safe_test_values} -> {safe_converted}")

        summary_stats = compute_summary_statistics(prices)
        print(f"compute_summary_statistics()    : {summary_stats}")

    def top_performers(self):
        print("\n" + "=" * 60)
        print("TOP PERFORMERS (List Comprehension)")
        print("=" * 60)

        top_by_rating = [
            (row["Product Name"], row["Rating"], row["Price_INR"])
            for _, row in self.df.iterrows()
            if row["Rating"] >= 4.5
        ]

        top_value = [
            (row["Product Name"], row["Price_INR"], row["Rating"])
            for _, row in self.df.iterrows()
            if row["Rating"] >= 4 and row["Price_INR"] <= self.df["Price_INR"].median()
        ]

        print(f"High Rated Products (≥4.5): {len(top_by_rating)}")
        print(f"Best Value Products: {len(top_value)}")

        print("\nSample Top Rated:")
        for item in top_by_rating[:5]:
            print(item)

    def combined_condition_products(self):
        print("\n" + "=" * 60)
        print("COMBINED CONDITION PRODUCTS (List of Dicts)")
        print("=" * 60)

        # List of dicts: products with rating > 4 and discount > 10%
        combined = [
            {
                "Product Name": row["Product Name"],
                "Rating": row["Rating"],
                "Discount": row["Discount"],
                "Price_INR": row["Price_INR"]
            }
            for _, row in self.df.iterrows()
            if row["Rating"] > 4 and row["Discount"] > (0.10 * row["Price_INR"])
        ]

        print(f"Products with Rating > 4 and Discount > 10% of price: {len(combined)}")

        if combined:
            print("\nSample:")
            for item in combined[:5]:
                print(item)
        elif not self.discount_available:
            print("List is empty as expected — 'Discount' unavailable from source.")
        else:
            print("No products matched this combined condition.")

    def category_groupby_analysis(self):
        print("\n" + "=" * 60)
        print("CATEGORY GROUPBY ANALYSIS")
        print("=" * 60)

        category_stats = self.df.groupby("Category").agg(
            Total_Products=("Product Name", "count"),
            Average_Price=("Price_INR", "mean"),
            Median_Rating=("Rating", "median"),
            Average_Rating=("Rating", "mean"),
            Estimated_Revenue=("Estimated_Revenue", "sum")
        ).round(2)

        print(category_stats.sort_values("Total_Products", ascending=False).head(10))

    def save_data(self):
        self.df.to_csv("clean_products.csv", index=False)

        print("\n" + "=" * 60)
        print("CLEAN CSV SAVED SUCCESSFULLY")
        print("=" * 60)
        print("File : clean_products.csv")
        print(f"Records : {len(self.df)}")
        print(f"Columns : {len(self.df.columns)}")

    def process_data(self):
        self.load_data()
        self.check_data_availability()
        self.clean_data()
        self.add_new_columns()
        self.create_product_dict()
        self.create_category_dicts()
        self.advanced_text_and_stats()
        self.top_performers()
        self.combined_condition_products()
        self.category_groupby_analysis()
        self.save_data()


if __name__ == "__main__":
    processor = DataProcessor()
    processor.process_data()