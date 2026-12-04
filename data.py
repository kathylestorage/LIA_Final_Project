# @author: Kathy Le

import pandas as pd

FILE = "marine_life_dataset.csv" #File name from Kaggle

#Columns used in analysis

DATE_COL = "Date"
SST_COL = "SST (°C)"
PH_COL = "pH level"
SPECIES_COL = "Species Observed"

#Physically plausible ranges, which allows us to determine invalid values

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

def examine_data(df):
     """Print an overview of the data: columns, types, missing values, statistics"""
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

def process_data(df):
     """Clean the data: fix types, remove duplicates, handle missing and invalid values."""
     df = df.copy()
     n_start = len(df)

     #1. Remove exact duplicate rows
     df = df.drop_duplicates()

     #2. Convert date column to datetime, values that can't be parsed become NaT
     df[DATE_COL] = pd.to_datetime(df[DATE_COL], errors="coerce")

     #3. Force analysis columns to numeric, text that is invalid becomes NaN
     for col in (SST_COL, PH_COL, SPECIES_COL):
          df[col] = pd.to_numeric(df[col], errors="coerce")

     #4. Drop rows missing any variable needed for the analysis
     df = df.dropna(subset=[DATE_COL, SST_COL, PH_COL, SPECIES_COL])

     #5. Remove physically invalid values
     for col, (low, high) in VALID_RANGES.items():
          if low is not None:
               df = df[df[col] >= low]
          if high is not None:
               df = df[df[col] <= high]
