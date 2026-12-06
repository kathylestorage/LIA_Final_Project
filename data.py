#data.py
# @author: Kathy Le

"""
Person C:

1) load_data(path): Read the raw CSV with pandas and return it
2) clean_data(df): Keep the columns needed, drop or fill missing and invalid
values, fix units
3) describe_data(df):Print the shape, column names, and basic stats
(mean, min, max)
4) save_results(df, results, path): Write results to a CSV using open()
and write()



"""

"""Data handling for the ocean climate analysis: load, describe, clean and save"""
from tarfile import data_filter

import pandas as pd

FILE = "realistic_ocean_climate_dataset.csv" #File name from Kaggle, raw dataset

#Columns used in analysis (match CSV headers)

date_col = "Date"
sst_col = "SST (°C)"
pH_col = "pH level"
species_col = "Species Observed"

#Physically plausible ranges, which allows us to detect invalid values

VALID_RANGES = {
     sst_col: (-2, 40),       #Because seawater freezes near -2°C, surface is rarely above 40 °C
     pH_col: (7.0, 9.0),      #Because pH of the open ocean is roughly 7.5-8.4
     species_col: (0, None),  #A count cannot be negative
}

def load_data(path=FILE):
     """ Load the raw CSV file into a DataFrame """
     try:
          df = pd.read_csv(path)
     except FileNotFoundError:
          raise SystemExit(f"File not found: {path}. Place the CSV next to this script.")
     print(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns from {path}")
     return df

def describe_data(df):
     """Print an overview: columns, types, missing values, duplicates, statistics"""
     print("\n--- First 5 rows ---")
     print(df.head())

     print("\n--- Columns and data types ---")
     print(df.dtypes)

     print("\n--- Missing values per column ---")
     print(df.isna().sum())

     print("\n--- Duplicate rows ---")
     print(df.duplicated().sum())

     print("\n--- Summary statistics (numeric columns) ---")
     print(df.describe())

def clean_data(df):
     """Clean the data: fix types, remove duplicates, handle missing and invalid values"""
     df = df.copy() #work on copy so the raw data is not modified
     n_start = len(df)

     #1. Remove exact duplicate rows (repeated rows make the regression biased)
     df = df.drop_duplicates()

     #2. Convert date column to datetime, values that cannot be parsed become NaT
     df[date_col] = pd.to_datetime(df[date_col], errors = "coerce")

     #3. Force analysis columns to numbers, invalid text becomes NaN instead of crashing
     for col in (sst_col, pH_col, species_col):
          df[col] = pd.to_numeric(df[col], errors = "coerce")

     #4. Drop rows missing any variable needed for the analysis
     df = df.dropna(subset = [date_col, sst_col, pH_col, species_col])

     #5. Remove physically invalid values (None = no limit on that side)
     for col, (low, high) in VALID_RANGES.items():
          if low is not None:
               df = df[df[col] >= low]
          if high is not None:
               df = df[df[col] <= high]

     #6. Create derived columns for the line plot
     df["Year"] = df[date_col].dt.year
     df["Month"] = df[date_col].dt.month

     #7. Reset index and report how many rows were removed
     df = df.reset_index(drop = True)
     print(f"\nCleaning complete: {n_start} -> {len(df)} rows"
           f"({n_start - len(df)} removed)")
     return df

def save_results(df, results, path):
     """Write the data and model results to a CSV file using open() and write ()"""
     with open(path, "w") as f:
         f.write(",".join(df.columns) + "\n")
         for _, row in df.iterrows():
              f.write(",".join([str(v) for v in row]) + "\n")
         f.write("\nMetric, Value\n")
         for name, value in results.items():
              f.write(f"{name}: {value}\n")


