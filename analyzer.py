import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

sns.set_theme(style="whitegrid")


class DataAnalyzer:

    def __init__(self):
        self.df = None

    def load_data(self):
        self.df = pd.read_csv("clean_products.csv")

        print("=" * 60)
        print("DATA LOADED SUCCESSFULLY")
        print("=" * 60)

        print(f"Total Records : {len(self.df)}")
        print(f"Total Columns : {len(self.df.columns)}")

        print("\nFirst 5 Records:")
        print(self.df.head())

    def basic_overview(self):
        print("\n" + "=" * 60)
        print("1. BASIC DATA OVERVIEW")
        print("=" * 60)

        print("\nDataset Shape:", self.df.shape)

        print("\nColumn Names:")
        print(self.df.columns.tolist())

        print("\nData Types:")
        print(self.df.dtypes)

        print("\nMissing Values:")
        print(self.df.isnull().sum())

        print("\nStatistical Summary:")
        print(
            self.df[
                ["Price_INR", "Rating", "Number of Reviews", "Price_Normalized"]
            ].describe().round(2)
        )

    def price_insights(self):
        print("\n" + "=" * 60)
        print("2. PRICE INSIGHTS (INR)")
        print("=" * 60)

        avg_price = self.df["Price_INR"].mean()
        min_price = self.df["Price_INR"].min()
        max_price = self.df["Price_INR"].max()
        median_price = self.df["Price_INR"].median()

        print(f"Average Price     : ₹{avg_price:,.2f}")
        print(f"Minimum Price     : ₹{min_price:,.2f}")
        print(f"Maximum Price     : ₹{max_price:,.2f}")
        print(f"Median Price      : ₹{median_price:,.2f}")

        cheapest = self.df.loc[self.df["Price_INR"].idxmin()]
        expensive = self.df.loc[self.df["Price_INR"].idxmax()]

        print(
            f"\nCheapest Product  : "
            f"{cheapest['Product Name']} "
            f"(₹{cheapest['Price_INR']:,.2f})"
        )

        print(
            f"Expensive Product : "
            f"{expensive['Product Name']} "
            f"(₹{expensive['Price_INR']:,.2f})"
        )

        print(f"\nAverage Final Price : ₹{self.df['Final_Price_INR'].mean():,.2f}")

    def rating_insights(self):
        print("\n" + "=" * 60)
        print("3. RATING INSIGHTS")
        print("=" * 60)

        print(f"Average Rating : {self.df['Rating'].mean():.2f}")
        print(f"Minimum Rating : {self.df['Rating'].min()}")
        print(f"Maximum Rating : {self.df['Rating'].max()}")

        print("\nRating Distribution:")
        print(self.df["Rating"].value_counts().sort_index())

        print("\nRating Level Distribution:")
        print(self.df["Rating_Level"].value_counts())

        correlation = self.df["Price_INR"].corr(self.df["Rating"])

        print("\n" + "-" * 40)
        print("CORRELATION ANALYSIS (Price vs Rating)")
        print("-" * 40)

        print(f"Correlation Coefficient : {correlation:.4f}")

        if correlation > 0.5:
            print("Interpretation : Strong Positive Correlation")
        elif correlation > 0.2:
            print("Interpretation : Weak Positive Correlation")
        elif correlation < -0.5:
            print("Interpretation : Strong Negative Correlation")
        elif correlation < -0.2:
            print("Interpretation : Weak Negative Correlation")
        else:
            print("Interpretation : Almost No Correlation")

        print("\nCorrelation Matrix:")
        print(
            self.df[
                ["Price_INR", "Rating", "Number of Reviews"]
            ].corr().round(3)
        )

    def category_insights(self):
        print("\n" + "=" * 60)
        print("4. CATEGORY INSIGHTS")
        print("=" * 60)

        print("\nTop 10 Categories by Product Count:")
        print(self.df["Category"].value_counts().head(10))

        print("\nCategory-wise Average Price (INR):")
        print(
            self.df.groupby("Category")["Price_INR"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .round(2)
        )

        print("\nCategory-wise Average Rating:")
        print(
            self.df.groupby("Category")["Rating"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .round(2)
        )

    def numerical_analysis(self):
        print("\n" + "=" * 60)
        print("5. NUMERICAL ANALYSIS")
        print("=" * 60)

        price_arr = self.df["Price_INR"].to_numpy()
        rating_arr = self.df["Rating"].to_numpy()
        review_arr = self.df["Number of Reviews"].to_numpy()

        print(f"Price Mean (NumPy)     : ₹{np.mean(price_arr):,.2f}")
        print(f"Price Std Dev (NumPy) : ₹{np.std(price_arr):,.2f}")
        print(f"Rating Mean (NumPy)   : {np.mean(rating_arr):.2f}")
        print(f"Review Mean (NumPy)   : {np.mean(review_arr):,.2f}")

        print(
            f"\nPrice Normalized Mean : "
            f"{self.df['Price_Normalized'].mean():.4f}"
        )

        print(
            f"Average Score         : "
            f"{self.df['Average_Score'].mean():.2f}"
        )

        print(
            f"Average Reviews       : "
            f"{self.df['Number of Reviews'].mean():.2f}"
        )

    def hot_picks(self):
        print("\n" + "=" * 60)
        print("6. HOT PICKS ANALYSIS")
        print("=" * 60)

        hot_picks = self.df[self.df["Hot_Pick"] == 1].copy()

        print(f"\nHot Picks Identified : {len(hot_picks)}")

        print("\nTop Hot Picks:")

        print(
            hot_picks[
                [
                    "Product Name",
                    "Price_INR",
                    "Rating",
                    "Category",
                    "Average_Score"
                ]
            ]
            .sort_values(
                by=["Rating", "Price_INR"],
                ascending=[False, True]
            )
            .head(10)
        )

        print(
            f"\nHot Pick Percentage : "
            f"{(len(hot_picks) / len(self.df) * 100):.2f}%"
        )

    def revenue_insights(self):
        print("\n" + "=" * 60)
        print("7. REVENUE INSIGHTS")
        print("=" * 60)

        total_revenue = self.df["Estimated_Revenue"].sum()
        average_revenue = self.df["Estimated_Revenue"].mean()
        max_revenue = self.df["Estimated_Revenue"].max()

        if total_revenue == 0:
            print(
                "NOTE: Estimated_Revenue is 0 across the dataset because "
                "the source website (books.toscrape.com) does not "
                "publish 'Number of Reviews', and revenue here is "
                "modeled as Final_Price x Reviews. This is a data-source "
                "limitation, not a calculation error — see README.md."
            )

        print(f"Total Estimated Revenue   : ₹{total_revenue:,.2f}")
        print(f"Average Estimated Revenue : ₹{average_revenue:,.2f}")
        print(f"Highest Estimated Revenue : ₹{max_revenue:,.2f}")

        top_revenue = self.df.loc[
            self.df["Estimated_Revenue"].idxmax()
        ]

        print(
            f"\nTop Revenue Product : "
            f"{top_revenue['Product Name']}"
        )

        print(
            f"Estimated Revenue    : "
            f"₹{top_revenue['Estimated_Revenue']:,.2f}"
        )

    def create_visualizations(self):
        print("\n" + "=" * 60)
        print("8. CREATING PROFESSIONAL VISUALIZATIONS")
        print("=" * 60)

        order = ["Poor", "Average", "Good", "Excellent"]

        # 1. Average Price by Category

        plt.figure(figsize=(13, 7))

        avg_price = (
            self.df.groupby("Category")["Price_INR"]
            .mean()
            .sort_values(ascending=False)
            .head(12)
            .reset_index()
        )

        ax = sns.barplot(
            data=avg_price,
            x="Category",
            y="Price_INR",
            color="#2E86AB",
            edgecolor="black"
        )

        for bar in ax.patches:
            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 50,
                f"₹{height:,.0f}",
                ha="center",
                va="bottom",
                fontsize=9
            )

        plt.title(
            "Average Price (INR) by Category - Top 12",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Category")
        plt.ylabel("Average Price (₹)")
        plt.xticks(rotation=40, ha="right")
        plt.tight_layout()

        plt.savefig(
            "Bar_Avg_Price.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Bar_Avg_Price.png saved")

        # 2. Rating Histogram

        plt.figure(figsize=(10, 6))

        sns.histplot(
            data=self.df,
            x="Rating",
            bins=5,
            color="#E94F37",
            edgecolor="black"
        )

        plt.title(
            "Distribution of Product Ratings",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Rating (1 to 5)")
        plt.ylabel("Number of Products")
        plt.xticks([1, 2, 3, 4, 5])
        plt.tight_layout()

        plt.savefig(
            "Histogram_Ratings.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Histogram_Ratings.png saved")

        # 3. Interactive Scatter Plot

        fig = px.scatter(
            self.df,
            x="Price_INR",
            y="Rating",
            color="Category",
            hover_name="Product Name",
            title="Price (INR) vs Rating - Interactive Analysis",
            labels={
                "Price_INR": "Price (₹)",
                "Rating": "Rating"
            },
            template="plotly_white"
        )

        fig.update_traces(
            marker=dict(
                size=9,
                opacity=0.75,
                line=dict(
                    width=0.5,
                    color="black"
                )
            )
        )

        fig.update_layout(
            title_font_size=16,
            title_x=0.5,
            legend_title_text="Category"
        )

        fig.write_html("Scatter_Price_Rating.html")

        print("Scatter_Price_Rating.html saved")

        # 4. Rating Level Count Plot

        plt.figure(figsize=(9, 5.5))

        ax = sns.countplot(
            data=self.df,
            x="Rating_Level",
            hue="Rating_Level",
            order=order,
            palette=[
                "#E74C3C",
                "#F39C12",
                "#27AE60",
                "#2980B9"
            ],
            legend=False,
            edgecolor="black"
        )

        for bar in ax.patches:
            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 1,
                int(height),
                ha="center",
                va="bottom",
                fontsize=11,
                fontweight="bold"
            )

        plt.title(
            "Number of Products by Rating Level",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Rating Level")
        plt.ylabel("Count")
        plt.tight_layout()

        plt.savefig(
            "Count_Rating_Level.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Count_Rating_Level.png saved")

        # 5. Box Plot

        plt.figure(figsize=(10, 6))

        sns.boxplot(
            data=self.df,
            x="Rating_Level",
            y="Price_INR",
            hue="Rating_Level",
            order=order,
            palette="Set2",
            width=0.6,
            legend=False
        )

        plt.title(
            "Price Distribution by Rating Level",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Rating Level")
        plt.ylabel("Price (₹)")
        plt.tight_layout()

        plt.savefig(
            "Boxplot_Price_Rating.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Boxplot_Price_Rating.png saved")

        # 6. Top Categories

        plt.figure(figsize=(10, 7))

        top_cat = self.df["Category"].value_counts().head(10)

        ax = sns.barplot(
            x=top_cat.values,
            y=top_cat.index,
            color="#1ABC9C",
            edgecolor="black"
        )

        for i, value in enumerate(top_cat.values):
            ax.text(
                value + 0.3,
                i,
                str(value),
                va="center",
                fontsize=10,
                fontweight="bold"
            )

        plt.title(
            "Top 10 Categories by Product Count",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Number of Products")
        plt.ylabel("Category")
        plt.tight_layout()

        plt.savefig(
            "Hbar_Top_Categories.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Hbar_Top_Categories.png saved")

        # 7. Rating Level Pie Chart

        plt.figure(figsize=(8, 8))

        rating_counts = (
            self.df["Rating_Level"]
            .value_counts()
            .reindex(order)
        )

        colors = [
            "#E74C3C",
            "#F39C12",
            "#27AE60",
            "#2980B9"
        ]

        explode = (
            0.02,
            0.02,
            0.02,
            0.05
        )

        plt.pie(
            rating_counts,
            labels=rating_counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=colors,
            explode=explode,
            textprops={"fontsize": 13}
        )

        plt.title(
            "Share of Rating Levels",
            fontsize=18,
            fontweight="bold"
        )

        plt.tight_layout()

        plt.savefig(
            "Pie_Rating_Level.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Pie_Rating_Level.png saved")

        # 8. Hot Picks Scatter Plot

        hot_picks = self.df[
            self.df["Hot_Pick"] == 1
        ]

        plt.figure(figsize=(10, 6))

        sns.scatterplot(
            data=hot_picks,
            x="Price_INR",
            y="Rating",
            hue="Rating",
            palette={
                4: "#DC8B0A",
                5: "#2235E5"
            },
            s=100,
            edgecolor="black"
        )

        plt.title(
            "Hot Picks - Price vs Rating",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Price (₹)")
        plt.ylabel("Rating")
        plt.yticks([4, 5])
        plt.tight_layout()

        plt.savefig(
            "Hot_Picks_Price_Rating.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print("Hot_Picks_Price_Rating.png saved")

    def generate_summary_report(self):
        print("\n" + "=" * 60)
        print("9. GENERATING SUMMARY REPORT")
        print("=" * 60)

        with open(
            "analysis_summary.txt",
            "w",
            encoding="utf-8"
        ) as f:

            f.write("=" * 60 + "\n")
            f.write("       PRODUCT INSIGHTS - ANALYSIS SUMMARY\n")
            f.write("=" * 60 + "\n\n")

            f.write(
                f"Total Products Analyzed : "
                f"{len(self.df)}\n"
            )

            f.write(
                f"Average Price (INR) : "
                f"₹{self.df['Price_INR'].mean():,.2f}\n"
            )

            f.write(
                f"Median Price (INR) : "
                f"₹{self.df['Price_INR'].median():,.2f}\n"
            )

            f.write(
                f"Highest Price (INR) : "
                f"₹{self.df['Price_INR'].max():,.2f}\n"
            )

            f.write(
                f"Lowest Price (INR) : "
                f"₹{self.df['Price_INR'].min():,.2f}\n"
            )

            f.write(
                f"Average Rating : "
                f"{self.df['Rating'].mean():.2f}\n"
            )

            f.write(
                f"Average Reviews : "
                f"{self.df['Number of Reviews'].mean():.2f}\n"
            )

            f.write(
                f"Most Common Category : "
                f"{self.df['Category'].mode()[0]}\n"
            )

            f.write(
                f"Total Categories : "
                f"{self.df['Category'].nunique()}\n"
            )

            f.write(
                f"Total Hot Picks : "
                f"{self.df['Hot_Pick'].sum()}\n"
            )

            f.write(
                f"Total Estimated Revenue : "
                f"₹{self.df['Estimated_Revenue'].sum():,.2f}\n\n"
            )

            f.write("Top 5 Categories by Count:\n")

            for category, count in (
                self.df["Category"]
                .value_counts()
                .head(5)
                .items()
            ):
                f.write(
                    f"  - {category}: "
                    f"{count} products\n"
                )

            f.write("\nTop 5 Hot Picks:\n")

            hot_picks = self.df[
                self.df["Hot_Pick"] == 1
            ]

            top_hot_picks = (
                hot_picks[
                    [
                        "Product Name",
                        "Price_INR",
                        "Rating",
                        "Category"
                    ]
                ]
                .sort_values(
                    by=["Rating", "Price_INR"],
                    ascending=[False, True]
                )
                .head(5)
            )

            for _, row in top_hot_picks.iterrows():

                f.write(
                    f"  - {row['Product Name']} | "
                    f"₹{row['Price_INR']:,.2f} | "
                    f"Rating: {row['Rating']:.0f} | "
                    f"Category: {row['Category']}\n"
                )

            f.write("\n" + "=" * 60 + "\n")
            f.write("Analysis completed successfully.\n")
            f.write("=" * 60 + "\n")

        print("analysis_summary.txt saved")

    def run_full_analysis(self):
        self.load_data()
        self.basic_overview()
        self.price_insights()
        self.rating_insights()
        self.category_insights()
        self.numerical_analysis()
        self.hot_picks()
        self.revenue_insights()
        self.create_visualizations()
        self.generate_summary_report()

        print("\n" + "=" * 60)
        print("FULL ANALYSIS COMPLETED SUCCESSFULLY")
        print("=" * 60)


if __name__ == "__main__":
    analyzer = DataAnalyzer()
    analyzer.run_full_analysis()