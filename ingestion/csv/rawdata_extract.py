"""
Data Extraction is carried out here.

- Reading the raw CSV files into DataFrames
"""

import pandas as pd
from pathlib import Path
import logger

def extraction(df_name, csv_file_path):
    print(f"{logger.now()} | Reading csv file into a pandas DataFrame: {df_name}")

    # csv_file_path = Path(file_path)

    if not csv_file_path.exists():
        raise FileNotFoundError(f"CSV file not found at path: {csv_file_path}")

    df = pd.read_csv(csv_file_path)
    print(f"{logger.now()} | Successfully read {df.shape[0]} rows from csv")

    return df