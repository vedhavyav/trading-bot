import logging

def setup_logging():
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # File handler for detailed logs
    file_handler = logging.FileHandler("trading_bot.log")
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(file_formatter)

    # We do NOT add a StreamHandler to keep the CLI clean
    
    # Avoid duplicate logs if called multiple times
    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger

logger = setup_logging()
