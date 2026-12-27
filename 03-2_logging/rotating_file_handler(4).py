
import logging
from logging.handlers import RotatingFileHandler

# Create a logger
logger = logging.getLogger("gemini_app")
logger.setLevel(logging.DEBUG)

# Define the log format
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create a rotating file handler
file_handler = RotatingFileHandler(
    "03-2_logging/application_rotating.log",
    maxBytes=500,
    backupCount=3,
    encoding="utf-8"
)

file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# Attach handler to logger
logger.addHandler(file_handler)

# Generate multiple log messages
for message_number in range(1, 31):
    logger.info(
        f"Gemini API request number {message_number} completed successfully."
    )

print("Log generation completed.")
print("Check the 03-2_logging folder for rotated log files.")
