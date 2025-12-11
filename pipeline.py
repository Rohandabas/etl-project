from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_to_sql

RAW_FILE = "data/raw_data.csv"
DB_PATH  = "database/etl_data.db"
TABLE    = "netflix_cleaned"

print("\n🚀 Starting ETL Pipeline...\n")

# Extract
df_raw = extract_data(RAW_FILE)

# Transform
df_clean = transform_data(df_raw)

# Load
load_to_sql(df_clean, DB_PATH, TABLE)

print("\n✅ ETL Pipeline Completed Successfully!")
