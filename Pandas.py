import pandas as pd
import numpy as np

# Load raw dataset
df = pd.read_csv('./data.csv')

# STEP:1 => EDA (INTIAL SHAPE)
# print(df.head())
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# Missing values
# print(df.isnull().sum())

# Exact Duplicates
print(f"Duplicated Rows: {df.duplicated().sum()}")

# Data Types and Summary
# print(df.info())
# print(df.describe())

for col in ['gender', 'city', 'category']:
    print(f"{col}: {df[col].unique()}")

# STEP 2 => CLEANING THE DATA

# Make a copy 
clean_df = df.copy()

# 1. Remove exact duplicates
clean_df = clean_df.drop_duplicates()

# 2. Standarize text columns (remove extra whitespaces and unify casing)
clean_df["city"] = clean_df['city'].str.strip().str.title()
clean_df['gender'] = clean_df["gender"].str.strip().str.capitalize()
clean_df['category'] = clean_df['category'].str.strip().str.title()

# Fix unrealistic outliers in "AGE" 
# clean_df.loc[(clean_df["age"] < 18) | clean_df['age'] > 100, "age" ] = np.nan

print(clean_df['age'])

clean_df.loc[(clean_df["age"] < 18) | (clean_df['age'] > 100), "age"] = np.nan
# Handle missing values (Imputation)

# Handle missing values (Imputation)



