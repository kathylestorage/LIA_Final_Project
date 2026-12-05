# @author: Kathy Le

"""Data handling for the ocean climate analysis: load, describe, clean and save"""
from tarfile import data_filter

import pandas as pd

FILE = "marine_life_dataset.csv" #File name from Kaggle, raw dataset

#Columns used in analysis (match CSV headers)

DATE_COL = "Date"
SST_COL = "SST (°C)"
PH_COL = "pH level"
SPECIES_COL = "Species Observed"

#Physically plausible ranges, which allows us to detect invalid values

VALID_RANGES = {
     SST_COL: (-2, 40),       #Because seawater freezes near -2°C, surface is rarely above 40 °C
     PH_COL: (7.0, 9.0),      #Because pH of the open ocean is roughly 7.5-8.4
     SPECIES_COL: (0, None),  #A count cannot be negative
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
     df[DATE_COL] = pd.to_datetime(df[DATE_COL], errors = "coerce")

     #3. Force analysis columns to numbers, invalid text becomes NaN instead of crashing
     for col in (SST_COL, PH_COL, SPECIES_COL):
          df[col] = pd.to_numeric(df[col], errors = "coerce")

     #4. Drop rows missing any variable needed for the analysis
     df = df.dropna(subset = [DATE_COL, SST_COL, PH_COL, SPECIES_COL])

     #5. Remove physically invalid values (None = no limit on that side)
     for col, (low, high) in VALID_RANGES.items():
          if low is not None:
               df = df[df[col] >= low]
          if high is not None:
               df = df[df[col] <= high]

     #6. Create derived columns for the line plot
     df["Year"] = df[DATE_COL].dt.year
     df["Month"] = df[DATE_COL].dt.month

     #7. Reset index and report how many rows were removed
     df = df.reset_index(drop = True)
     print(f"\nCleaning complete: {n_start} -> {len(df)} rows")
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

def main():
     data = load_data()
     describe_data(data)
     processed = clean_data(data)
     print(processed.head())

main()
