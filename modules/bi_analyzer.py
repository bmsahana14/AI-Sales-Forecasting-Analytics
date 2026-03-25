import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from utils.config import SALES_MASTER_CSV, PRODUCTS_MASTER_CSV, RFM_SEGMENTS_CSV, CHARTS_DIR
from utils.logger import setup_logger

logger = setup_logger("BIAnalyzer")

def perform_bi_analysis():
    logger.info("BI ANALYSIS: Starting Business Intelligence Analysis...")

    try:
        if not os.path.exists(SALES_MASTER_CSV) or not os.path.exists(PRODUCTS_MASTER_CSV):
            logger.warning("WARNING: Sources missing. Run DataProcessor first.")
            return

        # Load Data
        df_sales = pd.read_csv(SALES_MASTER_CSV)
        df_sales['date'] = pd.to_datetime(df_sales['date'])
        df_products = pd.read_csv(PRODUCTS_MASTER_CSV)

        # 1. Product Category Analysis
        df_merged = pd.merge(df_sales, df_products[['product_id', 'category']], on='product_id', how='left')
        top_categories = df_merged.groupby('category')['price'].sum().sort_values(ascending=False).head(10).reset_index()
        
        plt.figure(figsize=(12, 6))
        sns.barplot(data=top_categories, x='price', y='category', palette='magma')
        plt.title('Top 10 Product Categories by Revenue', fontsize=15)
        plt.tight_layout()
        cat_chart = os.path.join(CHARTS_DIR, 'top_categories_revenue.png')
        plt.savefig(cat_chart)
        logger.info(f"SUCCESS: Category Analysis saved to {cat_chart}")

        # 2. RFM Analysis
        snapshot_date = df_sales['date'].max() + pd.Timedelta(days=1)
        rfm = df_sales.groupby('customer_id').agg({
            'date': lambda x: (snapshot_date - x.max()).days,
            'order_id': 'count',
            'price': 'sum'
        }).reset_index()
        
        rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']
        
        # Simple Scoring
        rfm['r_score'] = pd.qcut(rfm['recency'], 5, labels=[5, 4, 3, 2, 1])
        rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
        rfm['m_score'] = pd.qcut(rfm['monetary'], 5, labels=[1, 2, 3, 4, 5])
        rfm['total_rfm'] = rfm['r_score'].astype(int) + rfm['f_score'].astype(int) + rfm['m_score'].astype(int)
        
        def segment_customer(score):
            if score >= 12: return 'Champions (VIP)'
            if score >= 9: return 'Loyal Customers'
            if score >= 6: return 'Potential Loyalists'
            return 'At Risk / Churn'
        
        rfm['segment'] = rfm['total_rfm'].apply(segment_customer)
        
        # Save segments
        rfm.to_csv(RFM_SEGMENTS_CSV, index=False)
        logger.info(f"SUCCESS: RFM Segments saved to {RFM_SEGMENTS_CSV}")

        # Pie Chart
        segment_counts = rfm['segment'].value_counts().reset_index()
        segment_counts.columns = ['segment', 'count']
        plt.figure(figsize=(10, 6))
        plt.pie(segment_counts['count'], labels=segment_counts['segment'], autopct='%1.1f%%', colors=sns.color_palette('viridis'))
        plt.title('Customer Segment Distribution', fontsize=15)
        seg_chart = os.path.join(CHARTS_DIR, 'customer_segments.png')
        plt.savefig(seg_chart)
        logger.info(f"SUCCESS: Segmentation chart saved to {seg_chart}")

        print("\nSUCCESS: BI MODULE COMPLETE!")

    except Exception as e:
        logger.error(f"ERROR in BI analysis: {e}")
        raise e

if __name__ == "__main__":
    perform_bi_analysis()
