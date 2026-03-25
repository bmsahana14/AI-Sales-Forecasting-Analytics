import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from utils.config import CHARTS_DIR, REPORTS_DIR
from utils.logger import setup_logger

logger = setup_logger("ReportGenerator")

def generate_pdf_report():
    output_filename = f"business_analytics_report_{datetime.now().strftime('%Y%m%d')}.pdf"
    output_path = os.path.join(REPORTS_DIR, output_filename)
    
    logger.info(f"REPORT: Generating PDF Report at {output_path}...")

    try:
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []

        # Styles
        title_style = styles['Heading1']
        title_style.alignment = 1 
        heading_style = styles['Heading2']
        normal_style = styles['Normal']

        # Header
        elements.append(Paragraph("AI-Driven Intelligent Business Insights Report", title_style))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style))
        elements.append(Spacer(1, 24))

        # Executive Summary
        elements.append(Paragraph("1. Executive Summary", heading_style))
        elements.append(Paragraph(
            "Synthesized view of historical sales, AI forecasting, and customer segments.", 
            normal_style
        ))
        elements.append(Spacer(1, 12))

        # Charts Section
        chart_files = [
            ('monthly_sales_trend.png', "Monthly Revenue Growth"),
            ('top_categories_revenue.png', "Top Product Categories"),
            ('customer_segments.png', "Customer Segment Distribution"),
            ('sales_forecast.png', "AI Revenue Projection")
        ]

        for chart_file, title in chart_files:
            path = os.path.join(CHARTS_DIR, chart_file)
            if os.path.exists(path):
                elements.append(Paragraph(title, styles['Heading3']))
                elements.append(Image(path, width=420, height=210))
                elements.append(Spacer(1, 20))
            else:
                logger.warning(f"WARNING: Chart missing for report: {chart_file}")

        elements.append(Spacer(1, 36))
        elements.append(Paragraph("--- End of Automated Report ---", normal_style))

        doc.build(elements)
        logger.info("SUCCESS: Comprehensive report generation successful.")
        print(f"\nSUCCESS: REPORT GENERATED: {output_path}")
        return output_path

    except Exception as e:
        logger.error(f"ERROR generating PDF: {e}")
        raise e

if __name__ == "__main__":
    generate_pdf_report()
