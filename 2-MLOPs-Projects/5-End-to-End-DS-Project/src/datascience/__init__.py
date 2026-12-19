import os
import sys
import logging

## Time -> Level Name (warning / error) -> Module name -> Log message
logging_str = "[%(asctime)s: %(levelname)s: %(module)s: %(message)s]"

log_dir = "logs"
log_filepath = os.path.join(log_dir, "logging.log")
os.makedirs(log_dir, exist_ok=True)

## Logging configuration
logging.basicConfig(

    ## Level name
    level = logging.INFO,
    
    ## Logging format
    format = logging_str,

    handlers = [
        logging.FileHandler(log_filepath),
        
        ## Output in the terminal itself
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger("datasciencelogger")