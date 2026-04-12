"""Centralized logging configuration for the pipeline."""

import logging


def setup_logger(name: str, level: str = "INFO") -> logging.Logger:
    """Create a configured logger with standard format."""
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level))
    handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s")
    )
    logger.addHandler(handler)
    return logger
