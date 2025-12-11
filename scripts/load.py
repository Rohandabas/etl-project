import pandas as pd
import sqlite3

def load_to_sql(df, db_path, table_name):
    """
    Load DataFrame into SQLite database.
    """
    print("📦 Loading data into SQL database...")

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)

    print("🎉 Data successfully loaded into:", table_name)
    conn.close()

if __name__ == "__main__":
    df = pd.read_csv("../data/cleaned_data.csv")
    load_to_sql(df, "../database/etl_data.db", "netflix_cleaned")
