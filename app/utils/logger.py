# app/utils/logger.py

import logging
import sys


def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger instance
    """

    logger = logging.getLogger(name)

    # Prevent duplicate logs on reload
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
        datefmt="%H:%M:%S"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)

    logger.propagate = False
    return logger
