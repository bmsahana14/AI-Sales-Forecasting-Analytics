import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from pmdarima.arima import auto_arima
from sklearn.metrics import mean_absolute_error, mean_squared_error
from utils.config import SALES_MASTER_CSV, CHARTS_DIR, TEST_SIZE_MONTHS, FORECAST_PERIODS
from utils.logger import setup_logger

logger = setup_logger("Forecaster")

def perform_forecasting():
    logger.info("FORECASTING: Starting Sales Forecasting Module...")

    try:
        if not os.path.exists(SALES_MASTER_CSV):
            logger.warning(f"WARNING: Sales data not found at {SALES_MASTER_CSV}")
            return

        # Load clean data
        df = pd.read_csv(SALES_MASTER_CSV)
        df['date'] = pd.to_datetime(df['date'])

        # Aggregate data: total sales per month
        monthly_sales = df.resample('ME', on='date')['price'].sum().reset_index()
        monthly_sales = monthly_sales.set_index('date')

        logger.info("SUCCESS: Data aggregated into monthly format.")

        # Train/Test Split
        train = monthly_sales[:-TEST_SIZE_MONTHS]
        test = monthly_sales[-TEST_SIZE_MONTHS:]

        # Fit AutoARIMA
        logger.info("MODELING: Training AutoARIMA model (stepwise search)...")
        model = auto_arima(train['price'], 
                           trace=False,
                           error_action='ignore', 
                           suppress_warnings=True, 
                           stepwise=True)

        model.fit(train['price'])
        logger.info("SUCCESS: Model trained successfully.")

        # Predict
        future_len = len(test) + FORECAST_PERIODS
        predictions = model.predict(n_periods=future_len)

        # Build prediction series
        last_train_date = train.index[-1]
        pred_dates = pd.date_range(start=last_train_date, periods=future_len + 1, freq='ME')[1:]
        pred_series = pd.Series(predictions, index=pred_dates)

        # Plotting
        plt.figure(figsize=(12, 6))
        plt.plot(train.index, train['price'], label='Training Data', color='#3498db', marker='o')
        plt.plot(test.index, test['price'], label='Actual Test Data', color='#2ecc71', marker='o')
        plt.plot(pred_series.index, pred_series, label='AI Forecast', color='#e74c3c', linestyle='--', marker='x')

        plt.title('Predictive Revenue Forecast (AutoARIMA)', fontsize=15)
        plt.xlabel('Date')
        plt.ylabel('Total Sales Revenue ($)')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)

        # Save Chart
        chart_path = os.path.join(CHARTS_DIR, 'sales_forecast.png')
        plt.savefig(chart_path)
        logger.info(f"SUCCESS: Forecast chart saved to {chart_path}")

        # Metrics
        test_predictions = pred_series.iloc[:len(test)]
        mae = mean_absolute_error(test['price'], test_predictions)
        rmse = np.sqrt(mean_squared_error(test['price'], test_predictions))

        logger.info(f"METRICS: Model Performance: MAE=${mae:,.2f}, RMSE=${rmse:,.2f}")
        print("\nSUCCESS: FORECASTING MODULE COMPLETE!")

    except Exception as e:
        logger.error(f"ERROR during forecasting: {e}")
        raise e

if __name__ == "__main__":
    perform_forecasting()
