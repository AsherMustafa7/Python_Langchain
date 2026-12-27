import logging

# Configure the logging system
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s"
)

# Generate log messages
logging.debug("Checking API configuration")

logging.info("Application started successfully")

logging.warning("API response is taking longer than expected")

logging.error("Gemini API request failed")

logging.critical("Application cannot continue")
