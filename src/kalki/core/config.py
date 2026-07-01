"""
Configuration settings for Kalki.
"""

from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Application information
APP_NAME = "Kalki"
APP_VERSION = "0.1.0"

# Project directories
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

# Logging configuration
LOG_LEVEL = "INFO"