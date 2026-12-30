import logging
from logging.handlers import RotatingFileHandler
import sys

from src.config import LOG_LEVEL, LOGS_DIR

LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger that writes to both console and a rotating log file."""
    logger = logging.getLogger(name)

    # Prevent adding duplicate handlers if get_logger() is called multiple times
    if logger.handlers:
        return logger

    level = getattr(logging, LOG_LEVEL, logging.INFO)
    logger.setLevel(level)
    logger.propagate = False  # Prevents duplicate logs when Streamlit runs later

    formatter = logging.Formatter(fmt=LOG_FORMAT, datefmt=DATE_FORMAT)

    # 1. Console handler (shows live progress in terminal)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 2. Rotating file handler (keeps max 3 backups of 5 MB each, UTF-8 safe for Windows)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    log_file = LOGS_DIR / "app.log"
    file_handler = RotatingFileHandler(
        filename=log_file,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


if __name__ == "__main__":
    test_logger = get_logger("src.logger")
    test_logger.info("Logger initialized successfully.")
    test_logger.warning("Sample warning: unsupported file skipped.")
    test_logger.error("Sample error: failed to read corrupted document.")
    print(f"\nCheck saved log file at: {LOGS_DIR / 'app.log'}")