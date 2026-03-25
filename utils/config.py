import os

# Project Root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data Directories
RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, "data", "processed")

# File Paths
SALES_MASTER_CSV = os.path.join(PROCESSED_DATA_DIR, "master_sales.csv")
PRODUCTS_MASTER_CSV = os.path.join(PROCESSED_DATA_DIR, "master_products.csv")
CUSTOMERS_MASTER_CSV = os.path.join(PROCESSED_DATA_DIR, "master_customers.csv")
RFM_SEGMENTS_CSV = os.path.join(PROCESSED_DATA_DIR, "rfm_segments.csv")

# Reports Directed
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
CHARTS_DIR = os.path.join(REPORTS_DIR, "charts")
LOGS_DIR = os.path.join(REPORTS_DIR, "logs")

# Forecast Settings
TEST_SIZE_MONTHS = 3
FORECAST_PERIODS = 6

# Ensure directories exist
for folder in [PROCESSED_DATA_DIR, CHARTS_DIR, LOGS_DIR]:
    os.makedirs(folder, exist_ok=True)
