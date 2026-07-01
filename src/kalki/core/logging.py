"""
Logging configuration for Kalki.
"""

import logging

from kalki.core.config import LOGS_DIR


def setup_logger() -> logging.Logger:
    """
    Configure and return the Kalki logger.
    """

    # Create logs directory if it doesn't exist
    LOGS_DIR.mkdir(exist_ok=True)

    log_file = LOGS_DIR / "kalki.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(),
        ],
    )

    return logging.getLogger("kalki")