"""
============================================================
visualization.py
------------------------------------------------------------
Create and Save Data Visualizations
============================================================
"""

import matplotlib.pyplot as plt
import seaborn as sns

from config import figure_path

# Graph Style
sns.set_style("whitegrid")


# ==========================================================
# Region Wise Trips
# ==========================================================

def plot_region(df):

    plt.figure(figsize=(8,5))

    sns.countplot(data=df, x="Region")

    plt.title("Trips by Region")
    plt.xlabel("Region")
    plt.ylabel("Trip Count")

    plt.tight_layout()

    plt.savefig(figure_path / "region_analysis.png")

    plt.show()


# ==========================================================
# Vehicle Type
# ==========================================================

def plot_vehicle(df):

    plt.figure(figsize=(8,5))

    sns.countplot(data=df, x="Vehicle_Type")

    plt.title("Vehicle Type Distribution")
    plt.xlabel("Vehicle Type")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(figure_path / "vehicle_type.png")

    plt.show()


# ==========================================================
# Payment Mode
# ==========================================================

def plot_payment(df):

    plt.figure(figsize=(8,5))

    sns.countplot(data=df, x="Payment_Mode")

    plt.title("Payment Mode")
    plt.xlabel("Payment Mode")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(figure_path / "payment_mode.png")

    plt.show()


# ==========================================================
# Trip Status
# ==========================================================

def plot_trip_status(df):

    plt.figure(figsize=(6,6))

    df["Trip_Status"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Trip Status")

    plt.ylabel("")

    plt.tight_layout()

    plt.savefig(figure_path / "trip_status.png")

    plt.show()


# ==========================================================
# Revenue by Region
# ==========================================================

def plot_revenue(df):

    revenue = df.groupby("Region")["Fare_INR"].sum()

    plt.figure(figsize=(8,5))

    revenue.plot(kind="bar")

    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")

    plt.tight_layout()

    plt.savefig(figure_path / "revenue_region.png")

    plt.show()


# ==========================================================
# Customer Rating
# ==========================================================

def plot_rating(df):

    plt.figure(figsize=(8,5))

    sns.boxplot(data=df, x="Region", y="Customer_Rating")

    plt.title("Customer Rating by Region")

    plt.tight_layout()

    plt.savefig(figure_path / "customer_rating.png")

    plt.show()


# ==========================================================
# Fare Distribution
# ==========================================================

def plot_fare(df):

    plt.figure(figsize=(8,5))

    sns.histplot(df["Fare_INR"], bins=20)

    plt.title("Fare Distribution")

    plt.tight_layout()

    plt.savefig(figure_path / "fare_distribution.png")

    plt.show()


# ==========================================================
# Distance Distribution
# ==========================================================

def plot_distance(df):

    plt.figure(figsize=(8,5))

    sns.histplot(df["Distance_km"], bins=20)

    plt.title("Distance Distribution")

    plt.tight_layout()

    plt.savefig(figure_path / "distance_distribution.png")

    plt.show()


# ==========================================================
# Correlation Heatmap
# ==========================================================

def plot_heatmap(df):

    plt.figure(figsize=(8,6))

    numeric_df = df.select_dtypes(include="number")

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="Blues"
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig(figure_path / "correlation_heatmap.png")

    plt.show()


# ==========================================================
# Generate All Graphs
# ==========================================================

def generate_visualization(df):

    print("\n" + "="*60)
    print("CREATING VISUALIZATIONS")
    print("="*60)

    plot_region(df)

    plot_vehicle(df)

    plot_payment(df)

    plot_trip_status(df)

    plot_revenue(df)

    plot_rating(df)

    plot_fare(df)

    plot_distance(df)

    plot_heatmap(df)

    print("\nAll graphs created successfully.")