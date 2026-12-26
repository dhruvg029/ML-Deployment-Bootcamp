import os
import sys
import logging

## Get the log directory and the format
log_dir = "logs"
logging_str = "[%(asctime)s: %(levelname)s: %(module)s: %(message)s]"
log_filepath = os.path.join(log_dir, "continuous_logs.log")

## Make directories
os.makedirs(log_dir, exist_ok=True)

## Update the basic configuration
logging.basicConfig(
    level = logging.INFO,
    format = logging_str,
    handlers=[
        logging.FileHandler(log_filepath),
        logging.StreamHandler(sys.stdout)
    ]
)

## Update the logger
logger = logging.getLogger("Logger-summarization")
