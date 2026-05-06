"""
Module: logger.py
Purpose: Centralized logging configuration for GeoLLM System.
"""

import logging
import os


def get_logger(name: str = "GeoLLM") -> logging.Logger:
    """
    Creates and returns a configured logger instance.

    Args:
        name (str): Logger name.

    Returns:
        logging.Logger: Configured logger object.
    """
    log_folder = "logs"
    os.makedirs(log_folder, exist_ok=True)

    log_file = os.path.join(log_folder, f"{name.lower()}.log")

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Avoid adding duplicate handlers
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
        console_handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
