# 🚀 AI-Based Intelligent Sales Forecasting & Business Analytics Suite

A professional-grade automated data pipeline for business intelligence, leveraging machine learning for sales forecasting and RFM analysis for customer segmentation.

## ✨ Key Features

- **Automated Data ETL**: Joins multiple sales, customer, and product datasets. Performs feature engineering and English translation.
- **Business Intelligence (BI)**:
  - **RFM Analysis**: Automatically segments customers into Champions, Loyalists, and At-Risk groups.
  - **Category Analytics**: Identifies high-value product categories.
- **Predictive AI Forecasting**: Uses **AutoARIMA** time-series modeling to project future revenues based on historical seasonality.
- **Interactive Dashboard**: Premium Streamlit implementation with 3D-feeling metrics, interactive Plotly charts, and custom filters.
- **Automatic Report Generation**: Compiles all insights into a professional PDF executive summary using `reportlab`.
- **Clean Architecture**: Modular structure with centralized logging and configuration.

## 📂 Project Structure

```text
├── data/
│   ├── raw/             # Input datasets (Olist/Kaggle)
│   └── processed/       # Cleaned and engineered data
├── modules/             # Pipeline components
│   ├── data_processor.py
│   ├── eda_visualizer.py
│   ├── forecaster.py
│   ├── bi_analyzer.py
│   └── report_generator.py
├── utils/               # Shared utilities
│   ├── config.py        # Centralized paths and settings
│   └── logger.py        # Module-specific logging setup
├── reports/             # Outputs
│   ├── charts/          # Generated PNG figures
│   ├── logs/            # Execution history
│   └── *.pdf            # Final business reports
├── dashboard.py         # Streamlit Web App
├── main.py              # Orchestration Script
└── requirements.txt     # Dependencies
```

## 🛠️ Installation & Usage

### 1. Requirements
Install dependencies:
```bash
pip install -r requirements.txt
```

### 2. Execution
Run the full automated backend pipeline in one go:
```bash
python main.py
```

### 3. Interactive Web App
Launch the visual dashboard:
```bash
streamlit run dashboard.py
```

## 📊 Analytics Methodology

- **Forecasting**: Uses `pmdarima` to perform a stepwise search for optimal $(p, d, q)$ parameters, ensuring accurate time-series projections.
- **Segmentation**: RFM scores are calculated based on quintiles of the dataset distribution to ensure segments are relative to the business's specific performance context.
