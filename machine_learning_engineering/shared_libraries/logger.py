"""Logging configuration for Machine Learning Engineering Agent."""

import logging
import sys
import os

# Default log level from environment variable, or INFO
LOG_LEVEL = os.environ.get("MLE_LOG_LEVEL", "INFO").upper()

# Create a custom logger
logger = logging.getLogger("mle_agent")

# Only configure if not already configured
if not logger.handlers:
    logger.setLevel(getattr(logging, LOG_LEVEL, logging.INFO))

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, LOG_LEVEL, logging.INFO))

    # Create formatter
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console_handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(console_handler)


def get_logger(name: str = "mle_agent") -> logging.Logger:
    """Get a logger instance as a child of the mle_agent logger."""
    if name == "mle_agent":
        return logger
    return logging.getLogger(f"mle_agent.{name}")
