# data.py
# @author: Kathy Le

import pandas as pd
def load_data(path):
     df = pd.read_csv(path)
     return df