import pandas as pd
import os

file_path = "data/raw/Online Retail.xlsx"

if not os.path.exists(file_path):
    print("ERROR: Dataset not found!")
else:
    df = pd.read_excel(file_path)

    print("\n========== DATASET INFORMATION ==========")

    print("\nFirst 5 records:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDataset loaded successfully!")