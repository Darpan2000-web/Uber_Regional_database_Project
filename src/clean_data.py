"""
============================================================
clean_data.py
------------------------------------------------------------
This file is used to clean the dataset.
============================================================
"""

import pandas as pd

from config import cleaned_data


# ============================================================
# Remove Duplicate Rows
# ============================================================

def remove_duplicates(df):

    print("\nRemoving duplicate rows...")

    duplicate_rows = df.duplicated().sum()

    print(f"Duplicate Rows Found : {duplicate_rows}")

    df = df.drop_duplicates()

    print(f"Dataset Shape : {df.shape}")

    return df


# ============================================================
# Handle Missing Values
# ============================================================

def handle_missing_values(df):

    print("\nHandling missing values...")

    print("\nMissing Values Before Cleaning")
    print(df.isnull().sum())

    # Numeric columns
    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:

        df[column] = df[column].fillna(df[column].median())

    # Categorical columns
    categorical_columns = df.select_dtypes(include="object").columns

    for column in categorical_columns:

        df[column] = df[column].fillna(df[column].mode()[0])

    print("\nMissing Values After Cleaning")
    print(df.isnull().sum())

    return df


# ============================================================
# Standardize Text
# ============================================================

def standardize_text(df):

    print("\nStandardizing text columns...")

    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:

        df[column] = df[column].str.strip()

    return df


# ============================================================
# Convert Data Types
# ============================================================

def convert_data_types(df):

    print("\nConverting data types...")

    if "Trip_Date" in df.columns:

        df["Trip_Date"] = pd.to_datetime(df["Trip_Date"])

    return df


# ============================================================
# Save Clean Dataset
# ============================================================

def save_clean_dataset(df):

    print("\nSaving cleaned dataset...")

    df.to_csv(cleaned_data, index=False)

    print(f"Dataset Saved Successfully")
    print(f"Location : {cleaned_data}")


# ============================================================
# Complete Cleaning Function
# ============================================================

def clean_dataset(df):

    print("\n" + "=" * 60)
    print("DATA CLEANING")
    print("=" * 60)

    df = remove_duplicates(df)

    df = handle_missing_values(df)

    df = standardize_text(df)

    df = convert_data_types(df)

    save_clean_dataset(df)

    print("\nCleaning Completed Successfully.")

    return df