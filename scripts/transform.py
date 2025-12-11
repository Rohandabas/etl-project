import pandas as pd

def transform_data(df):
    """
    Clean and transform raw data.
    """
    print("🔧 Transforming data...")

    # 1. Remove duplicates
    df = df.drop_duplicates()

    # 2. Drop rows where title is missing
    df = df.dropna(subset=['title'])

    # 3. Standardize text to uppercase
    df['title'] = df['title'].str.upper()

    # 4. Convert date_added into datetime
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

    print("✨ Transformation complete!")
    return df

if __name__ == "__main__":
    raw_df = pd.read_csv("../data/raw_data.csv")
    clean_df = transform_data(raw_df)
    clean_df.to_csv("../data/cleaned_data.csv", index=False)
    print(clean_df.head())
