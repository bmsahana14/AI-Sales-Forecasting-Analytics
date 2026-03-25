import os
import sys
import time
from utils.logger import setup_logger

logger = setup_logger("MainPipeline")

def run_pipeline():
    logger.info("STARTING: AI-Based Intelligent Sales Forecasting & Business Analytics Suite...")
    line = "="*80
    print(line)
    
    # Step 1: Data Processing
    logger.info("[STEP 1/5] Running Data Processor...")
    try:
        from modules.data_processor import clean_data
        clean_data()
        time.sleep(0.5)
    except Exception as e:
        logger.error(f"FAILED during Data Processing: {e}")
        sys.exit(1)
        
    # Step 2: EDA & Visualization
    logger.info("[STEP 2/5] Running Exploratory Data Analysis...")
    try:
        from modules.eda_visualizer import perform_eda
        perform_eda()
        time.sleep(0.5)
    except Exception as e:
        logger.error(f"FAILED during EDA: {e}")
        sys.exit(1)
        
    # Step 3: Sales Forecasting
    logger.info("[STEP 3/5] Running Predictive Forecaster...")
    try:
        from modules.forecaster import perform_forecasting
        perform_forecasting()
        time.sleep(0.5)
    except Exception as e:
        logger.error(f"FAILED during Forecasting: {e}")
        sys.exit(1)
        
    # Step 4: BI Analysis
    logger.info("[STEP 4/5] Running BI Analyzer (RFM & Categories)...")
    try:
        from modules.bi_analyzer import perform_bi_analysis
        perform_bi_analysis()
        time.sleep(0.5)
    except Exception as e:
        logger.error(f"FAILED during BI Analysis: {e}")
        sys.exit(1)
        
    # Step 5: Report Generation
    logger.info("[STEP 5/5] Generating Automated PDF Report...")
    try:
        from modules.report_generator import generate_pdf_report
        generate_pdf_report()
    except Exception as e:
        logger.error(f"FAILED during Report Generation: {e}")
        sys.exit(1)
        
    print(line)
    logger.info("SUCCESS: ALL PIPELINE STEPS COMPLETED SUCCESSFULLY!")
    print("\nTo view the interactive dashboard, run:")
    print("   streamlit run dashboard.py")

if __name__ == "__main__":
    run_pipeline()
