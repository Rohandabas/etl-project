import pandas as pd

def extract_data(filepath):
    """
    Extract data from CSV file and return DataFrame.
    """
    print("📥 Extracting data...")
    df = pd.read_csv(filepath)
    print("👍 Extraction complete!")
    return df

if __name__ == "__main__":
    df = extract_data("../data/raw_data.csv")
    print(df.head())
