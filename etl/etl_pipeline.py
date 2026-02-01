from extract import extract_data
from transform import transform_data
from load import load_data

RAW_DATA_PATH = "data/raw/retail_sales_raw.csv"
DB_PATH = "database/retail_sales.db"

def run_etl():
    df = extract_data(RAW_DATA_PATH)
    df_clean = transform_data(df)
    load_data(df_clean, DB_PATH)

if __name__ == "__main__":
    run_etl()
