"""
============================================================
eda.py
------------------------------------------------------------
Perform Exploratory Data Analysis (EDA)
============================================================
"""

import pandas as pd

from config import eda_report_path


# ==========================================================
# Dataset Overview
# ==========================================================

def dataset_overview(df):

    print("\n" + "=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nColumns")
    print(df.columns.tolist())


# ==========================================================
# Region Analysis
# ==========================================================

def region_analysis(df):

    print("\n" + "=" * 60)
    print("REGION ANALYSIS")
    print("=" * 60)

    region = df["Region"].value_counts()

    print(region)

    region.to_csv(
        eda_report_path / "region_analysis.csv",
        header=["Trip_Count"]
    )


# ==========================================================
# Vehicle Type Analysis
# ==========================================================

def vehicle_analysis(df):

    print("\n" + "=" * 60)
    print("VEHICLE TYPE ANALYSIS")
    print("=" * 60)

    vehicle = df["Vehicle_Type"].value_counts()

    print(vehicle)

    vehicle.to_csv(
        eda_report_path / "vehicle_analysis.csv",
        header=["Count"]
    )


# ==========================================================
# Payment Mode Analysis
# ==========================================================

def payment_analysis(df):

    print("\n" + "=" * 60)
    print("PAYMENT MODE ANALYSIS")
    print("=" * 60)

    payment = df["Payment_Mode"].value_counts()

    print(payment)

    payment.to_csv(
        eda_report_path / "payment_analysis.csv",
        header=["Count"]
    )


# ==========================================================
# Trip Status Analysis
# ==========================================================

def trip_status_analysis(df):

    print("\n" + "=" * 60)
    print("TRIP STATUS ANALYSIS")
    print("=" * 60)

    status = df["Trip_Status"].value_counts()

    print(status)

    status.to_csv(
        eda_report_path / "trip_status_analysis.csv",
        header=["Count"]
    )


# ==========================================================
# Revenue Analysis
# ==========================================================

def revenue_analysis(df):

    print("\n" + "=" * 60)
    print("REVENUE BY REGION")
    print("=" * 60)

    revenue = df.groupby("Region")["Fare_INR"].sum()

    print(revenue)

    revenue.to_csv(
        eda_report_path / "revenue_analysis.csv",
        header=["Revenue"]
    )


# ==========================================================
# Customer Rating Analysis
# ==========================================================

def rating_analysis(df):

    print("\n" + "=" * 60)
    print("CUSTOMER RATING")
    print("=" * 60)

    rating = df.groupby("Region")["Customer_Rating"].mean()

    print(rating)

    rating.to_csv(
        eda_report_path / "rating_analysis.csv",
        header=["Average_Rating"]
    )


# ==========================================================
# Distance Analysis
# ==========================================================

def distance_analysis(df):

    print("\n" + "=" * 60)
    print("DISTANCE ANALYSIS")
    print("=" * 60)

    print(df["Distance_km"].describe())

    df["Distance_km"].describe().to_csv(
        eda_report_path / "distance_analysis.csv"
    )


# ==========================================================
# Fare Analysis
# ==========================================================

def fare_analysis(df):

    print("\n" + "=" * 60)
    print("FARE ANALYSIS")
    print("=" * 60)

    print(df["Fare_INR"].describe())

    df["Fare_INR"].describe().to_csv(
        eda_report_path / "fare_analysis.csv"
    )


# ==========================================================
# Generate Complete EDA Report
# ==========================================================

def generate_eda_report(df):

    print("\n" + "=" * 60)
    print("EXPLORATORY DATA ANALYSIS")
    print("=" * 60)

    dataset_overview(df)

    region_analysis(df)

    vehicle_analysis(df)

    payment_analysis(df)

    trip_status_analysis(df)

    revenue_analysis(df)

    rating_analysis(df)

    distance_analysis(df)

    fare_analysis(df)

    print("\nEDA Completed Successfully.")