import logging
import os
from datetime import datetime

# Ensure logs directory exists
LOG_DIR = "reports/logs"
os.makedirs(LOG_DIR, exist_ok=True)

# Define log file name with timestamp
LOG_FILE = os.path.join(LOG_DIR, f"pipeline_{datetime.now().strftime('%Y%m%d')}.log")

def setup_logger(module_name):
    """
    Standard logger setup for all modules.
    """
    logger = logging.getLogger(module_name)
    logger.setLevel(logging.INFO)

    # Create handlers
    c_handler = logging.StreamHandler()
    f_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
    c_handler.setLevel(logging.INFO)
    f_handler.setLevel(logging.INFO)

    # Create formatters and add it to handlers
    log_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    c_handler.setFormatter(log_format)
    f_handler.setFormatter(log_format)

    # Add handlers to the logger
    if not logger.handlers:
        logger.addHandler(c_handler)
        logger.addHandler(f_handler)

    return logger
