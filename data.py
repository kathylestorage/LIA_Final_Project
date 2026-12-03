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