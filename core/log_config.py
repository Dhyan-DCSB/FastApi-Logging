import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logging():
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    log_file = os.path.join(log_dir, "rotate-app.log")

    # Create Handlers
    # file_handler = logging.FileHandler(log_file)
    stream_handler = logging.StreamHandler()
    rotate_file_handler = RotatingFileHandler(
        log_file, maxBytes=5 * 1024 * 1024, backupCount=5
    )

    # Create Formatters
    formatter = logging.Formatter(
        "{asctime} : {name} - {levelname} - {filename}:{funcName}: {lineno} - {message}",
        style="{",
    )
    # file_handler.setFormatter(formatter)
    stream_handler.setFormatter(formatter)
    rotate_file_handler.setFormatter(formatter)
    logger = logging.getLogger("FastAPI-LOGGING")
    logger.setLevel(logging.DEBUG)
    logger.handlers = []  # Clear existing handlers
    # logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    logger.addHandler(rotate_file_handler)

    return logger


logger = setup_logging()
