import logging
import os
from logging.handlers import RotatingFileHandler
from rich.logging import RichHandler

def setup_logger():
    """
    Creates and returns a logger that writes logs to a file and also shows them in the console.
    The console output is formatted using Rich to make it easier to read.
    """
    # Create the logs folder if it is not already present
    if not os.path.exists("logs"):
        os.makedirs("logs")

    log_file = "logs/trading_bot.log"

    # Initialize a custom logger for the trading bot
    logger = logging.getLogger("binance_bot")
    logger.setLevel(logging.DEBUG) # Base level set to DEBUG so everything gets captured

    # Clear existing handlers to avoid duplicate log messages
    if logger.hasHandlers():
        logger.handlers.clear()

    # 1. File Handler (stores logs in a file and rotates when file size exceeds 5MB)
    file_formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(module)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler = RotatingFileHandler(
        log_file, maxBytes=5 * 1024 * 1024, backupCount=2
    )
    file_handler.setLevel(logging.DEBUG) # Save detailed logs such as API responses
    file_handler.setFormatter(file_formatter)

    # 2. Console Handler (prints logs to the terminal with clean formatting)
    console_handler = RichHandler(
        rich_tracebacks=True, 
        show_time=False, 
        show_path=False, 
        markup=True
    )
    console_handler.setLevel(logging.INFO) # Only show important messages in the console

    # Attach both handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

# Create a global logger instance so it can be used anywhere in the project
logger = setup_logger()