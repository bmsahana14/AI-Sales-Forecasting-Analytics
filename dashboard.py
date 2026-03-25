import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import datetime
from pmdarima.arima import auto_arima
from utils.config import SALES_MASTER_CSV, RFM_SEGMENTS_CSV, PRODUCTS_MASTER_CSV, CHARTS_DIR

# Set PAGE CONFIG
st.set_page_config(page_title="AI Analytics & Forecasting Suite", page_icon="📈", layout="wide")

# Custom CSS for Premium "Glassmorphism" Look
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    /* Global Styles */
    .main {
        background: #f8faff;
        font-family: 'Inter', sans-serif;
    }
    
    /* Metrics Styling */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem !important;
        font-weight: 700 !important;
        color: #1e3d59 !important;
    }
    
    .stMetric {
        background: white;
        padding: 25px !important;
        border-radius: 15px !important;
        border: 1px solid #eef2f6 !important;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05) !important;
        transition: all 0.3s ease;
    }
    
    .stMetric:hover {
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1) !important;
        transform: translateY(-2px);
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #eef2f6;
    }
    
    /* Sidebar Widgets */
    .stMultiSelect, .stDateInput {
        background: #fcfdfe;
        border-radius: 10px;
    }

    /* Titles */
    h1 {
        color: #0f172a !important;
        letter-spacing: -0.02em;
        font-weight: 800 !important;
    }
    h2, h3 {
        color: #1e293b !important;
        font-weight: 600 !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f1f5f9;
        border-radius: 10px 10px 0 0;
        gap: 1px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    .stTabs [aria-selected="true"] {
        background-color: #3b82f6 !important;
        color: white !important;
    }

    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%) !important;
        color: white !important;
        border: none !important;
        padding: 15px !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2) !important;
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.4) !important;
        transform: scale(1.02);
    }
    </style>
    """, unsafe_allow_html=True)

# Data Loading Logic
@st.cache_data
def load_full_data():
    if os.path.exists(SALES_MASTER_CSV):
        df = pd.read_csv(SALES_MASTER_CSV)
        df['date'] = pd.to_datetime(df['date'])
        
        # Merge Categories
        if os.path.exists(PRODUCTS_MASTER_CSV):
            df_p = pd.read_csv(PRODUCTS_MASTER_CSV)
            df = pd.merge(df, df_p[['product_id', 'category']], on='product_id', how='left')
            
        # Merge RFM Segments
        if os.path.exists(RFM_SEGMENTS_CSV):
            df_r = pd.read_csv(RFM_SEGMENTS_CSV)
            df = pd.merge(df, df_r[['customer_id', 'segment']], on='customer_id', how='left')
            
        return df
    return None

@st.cache_data
def load_rfm_only():
    if os.path.exists(RFM_SEGMENTS_CSV):
        return pd.read_csv(RFM_SEGMENTS_CSV)
    return None

# AI Forecasting Function
@st.cache_data
def run_dynamic_forecast(df_input):
    if df_input is None or len(df_input) < 10:
        return None
    
    # Monthly Aggregation
    mon = df_input.resample('ME', on='date')['price'].sum().to_frame()
    if len(mon) < 3:
        return "TOO_LITTLE_DATA"
    
    try:
        # Fit Model
        model = auto_arima(mon['price'], 
                           trace=False,
                           error_action='ignore', 
                           suppress_warnings=True, 
                           stepwise=True)
        model.fit(mon['price'])
        
        # Forecast
        n_periods = 6
        preds = model.predict(n_periods=n_periods)
        
        # Create Result DF
        mon['type'] = 'Actual'
        last_date = mon.index[-1]
        p_dates = pd.date_range(start=last_date, periods=n_periods+1, freq='ME')[1:]
        
        p_df = pd.DataFrame({'date': p_dates, 'price': preds, 'type': 'AI Forecast'})
        plot_df = pd.concat([mon.reset_index(), p_df])
        
        fig = px.line(plot_df, x='date', y='price', color='type', markers=True,
                      title="Custom AI Revenue Projection (Next 6 Months)",
                      template="plotly_white", color_discrete_map={'Actual': '#3498db', 'AI Forecast': '#e74c3c'})
        return fig
    except:
        return None

# Sidebar Configuration
st.sidebar.title("📈 Advanced Filters")
st.sidebar.markdown("Slice and dice your business data.")

df_sales = load_full_data()
df_rfm = load_rfm_only()

if df_sales is not None:
    # 1. Date Filter
    min_date, max_date = df_sales['date'].min().to_pydatetime(), df_sales['date'].max().to_pydatetime()
    date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date])
    
    # 2. Category Filter
    if 'category' in df_sales.columns:
        categories = sorted(df_sales['category'].dropna().unique())
        selected_cats = st.sidebar.multiselect("Select Product Categories", categories, default=categories[:10])
    
    # 3. Customer Segment Filter
    if 'segment' in df_sales.columns:
        segments = sorted(df_sales['segment'].dropna().unique())
        selected_segs = st.sidebar.multiselect("Select Customer Segments", segments, default=segments)

    st.title("💼 AI Sales Analytics & Forecasting")
    st.markdown("Automated insights from raw data to executive PDF.")
    
    tab1, tab2, tab3 = st.tabs(["📊 Performance Overview", "👥 Customer Segmentation", "🔮 Predictive Forecasting"])

    with tab1:
        # Dynamic Filtering
        mask = pd.Series(True, index=df_sales.index)
        
        if len(date_range) == 2:
            mask &= (df_sales['date'].dt.date >= date_range[0]) & (df_sales['date'].dt.date <= date_range[1])
        
        if 'category' in df_sales.columns and selected_cats:
            mask &= df_sales['category'].isin(selected_cats)
            
        if 'segment' in df_sales.columns and selected_segs:
            mask &= df_sales['segment'].isin(selected_segs)
            
        df_filt = df_sales[mask]

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Revenue", f"${df_filt['price'].sum():,.0f}")
        c2.metric("Orders", f"{df_filt['order_id'].nunique():,}")
        c3.metric("Avg Ticket", f"${df_filt.groupby('order_id')['price'].sum().mean():,.2f}")
        c4.metric("Customers", f"{df_filt['customer_id'].nunique():,}")

        st.divider()
        col_la, col_lb = st.columns(2)
        with col_la:
            st.subheader("Monthly Revenue Growth")
            mon_df = df_filt.set_index('date').resample('ME')['price'].sum().reset_index()
            st.plotly_chart(px.area(mon_df, x='date', y='price', color_discrete_sequence=['#3498db']), use_container_width=True)
        with col_lb:
            st.subheader("Top Category Performance")
            img_path = os.path.join(CHARTS_DIR, 'top_categories_revenue.png')
            if os.path.exists(img_path): st.image(img_path)
            else: st.info("Run BI Analysis to see charts.")

    with tab2:
        st.header("Customer Segmentation (RFM)")
        if df_rfm is not None:
            cl1, cl2 = st.columns([1, 2])
            with cl1:
                seg_counts = df_rfm['segment'].value_counts().reset_index()
                st.plotly_chart(px.pie(seg_counts, values='count', names='segment', hole=0.4), use_container_width=True)
            with cl2:
                st.dataframe(df_rfm.drop(columns=['customer_id']).head(100), use_container_width=True)

    with tab3:
        st.header("🔮 Custom AI Revenue Projection")
        st.markdown("This forecast updates based on the **Filters** you selected in the sidebar.")
        
        forecast_fig = run_dynamic_forecast(df_filt)
        
        if forecast_fig == "TOO_LITTLE_DATA":
            st.warning("Insufficient monthly data points for a dynamic forecast. Please expand your date range.")
        elif forecast_fig is not None:
            st.plotly_chart(forecast_fig, use_container_width=True)
        else:
            # Fallback to the static image from main.py if dynamic fails
            st.info("Loading baseline forecast...")
            f_path = os.path.join(CHARTS_DIR, 'sales_forecast.png')
            if os.path.exists(f_path): st.image(f_path)
            else: st.warning("Forecast model not trained yet.")

    st.divider()
    with st.container():
        st.subheader("📝 Export Business Insights")
        st.markdown("Generate a high-resolution PDF report containing all current filtered insights.")
        if st.button("Generate Executive PDF Report"):
            from modules.report_generator import generate_pdf_report
            report_path = generate_pdf_report()
            
            if report_path and os.path.exists(report_path):
                with open(report_path, "rb") as f:
                    st.download_button(
                        label="📥 Download PDF Report",
                        data=f,
                        file_name=os.path.basename(report_path),
                        mime="application/pdf"
                    )
                st.success(f"Report Generated! Click the button above to download.")
            else:
                st.error("Failed to generate report.")
    
    st.markdown("---")
    st.caption("AI Sales Analytics Suite v2.0 | Precision Business Intelligence")

else:
    st.error("Data missing. Run `main.py` first.")
