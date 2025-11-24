import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

def clean_data(df):
    # Example preprocessing: fill missing values
    df = df.fillna(0)
    return df
