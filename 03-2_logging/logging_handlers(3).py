
import logging

# Create a logger
logger = logging.getLogger("gemini_app")
logger.setLevel(logging.DEBUG)

# Define the log format, same for both handlers
formatter = logging.Formatter(
    "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create a terminal handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

# Create a file handler
file_handler = logging.FileHandler(
    "03-2_logging/application.log",
    encoding="utf-8"
)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# Attach handlers to the logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# Generate log messages
logger.debug("Checking Gemini configuration")
logger.info("Gemini application started")
logger.warning("API response is taking longer than expected")
logger.error("Gemini API request failed")
logger.critical("Application cannot continue")
