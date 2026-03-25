import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from utils.config import SALES_MASTER_CSV, CHARTS_DIR
from utils.logger import setup_logger

logger = setup_logger("EDAVisualizer")

def perform_eda():
    logger.info("EDA: Starting Exploratory Data Analysis...")

    try:
        # Load our clean data
        if not os.path.exists(SALES_MASTER_CSV):
            logger.warning(f"WARNING: Sales data missing at {SALES_MASTER_CSV}")
            return

        df = pd.read_csv(SALES_MASTER_CSV)
        df['date'] = pd.to_datetime(df['date'])
        
        # 💰 CHART 1: Monthly Sales Trend
        monthly_sales = df.resample('ME', on='date')['price'].sum().reset_index()
        
        plt.figure(figsize=(12, 6))
        sns.lineplot(data=monthly_sales, x='date', y='price', marker='o', color='#2ecc71')
        plt.title('Monthly Sales Performance Trend', fontsize=15)
        plt.xlabel('Date')
        plt.ylabel('Total Revenue ($)')
        plt.grid(True, linestyle='--', alpha=0.7)
        
        # Save chart
        plt.savefig(os.path.join(CHARTS_DIR, 'monthly_sales_trend.png'))
        logger.info("SUCCESS: Monthly Sales Trend chart saved.")

        # 🛍️ CHART 2: Sales by Day of Week
        plt.figure(figsize=(10, 6))
        order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        sns.countplot(data=df, x='day_of_week', order=order, palette='viridis')
        plt.title('Distribution of Orders by Day', fontsize=15)
        
        # Save chart
        plt.savefig(os.path.join(CHARTS_DIR, 'daily_order_count.png'))
        logger.info("SUCCESS: Daily Order Count chart saved.")

        print(f"\nSUCCESS: EDA COMPLETE! Check the '{CHARTS_DIR}' folder.")

    except Exception as e:
        logger.error(f"ERROR in EDA: {e}")
        raise e

if __name__ == "__main__":
    perform_eda()
