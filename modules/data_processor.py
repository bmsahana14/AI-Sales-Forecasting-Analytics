import pandas as pd
import os
from utils.config import RAW_DATA_DIR, SALES_MASTER_CSV, PRODUCTS_MASTER_CSV, CUSTOMERS_MASTER_CSV
from utils.logger import setup_logger

logger = setup_logger("DataProcessor")

def clean_data():
    logger.info("CLEANING: Starting Data Cleaning Process...")

    try:
        # Load raw files
        logger.info("Loading raw datasets...")
        df_orders = pd.read_csv(os.path.join(RAW_DATA_DIR, "olist_orders_dataset.csv"))
        df_items = pd.read_csv(os.path.join(RAW_DATA_DIR, "olist_order_items_dataset.csv"))
        df_customers_raw = pd.read_csv(os.path.join(RAW_DATA_DIR, "olist_customers_dataset.csv"))
        
        # Merge orders + items
        sales = pd.merge(df_orders, df_items, on="order_id", how="inner")
        logger.info(f"SUCCESS: Joined Orders + Items: {len(sales)} total lines.")

        # Fix dates
        sales['order_purchase_timestamp'] = pd.to_datetime(sales['order_purchase_timestamp'])
        sales = sales.rename(columns={'order_purchase_timestamp': 'date'})
        
        # Feature Engineering
        sales['year'] = sales['date'].dt.year
        sales['month'] = sales['date'].dt.month
        sales['day_of_week'] = sales['date'].dt.day_name()
        logger.info("SUCCESS: Feature Engineering: DateTime features extracted.")

        # Load Products & Translate
        df_products = pd.read_csv(os.path.join(RAW_DATA_DIR, "olist_products_dataset.csv"))
        df_trans = pd.read_csv(os.path.join(RAW_DATA_DIR, "product_category_name_translation.csv"))
        
        df_products = pd.merge(df_products, df_trans, on="product_category_name", how="left")
        df_products = df_products.drop(columns=['product_category_name'])
        df_products = df_products.rename(columns={'product_category_name_english': 'category'})
        logger.info("SUCCESS: Products translated and filtered.")

        # Save processed data
        sales.to_csv(SALES_MASTER_CSV, index=False)
        df_products.to_csv(PRODUCTS_MASTER_CSV, index=False)
        df_customers_raw.to_csv(CUSTOMERS_MASTER_CSV, index=False)
        
        logger.info(f"SUCCESS: Data processing complete. Files saved in processed directory.")

    except Exception as e:
        logger.error(f"ERROR during cleaning: {e}")
        raise e

if __name__ == "__main__":
    clean_data()
