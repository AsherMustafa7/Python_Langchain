
import logging

# Configure the root logging system
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create two custom loggers
database_logger = logging.getLogger("database")

gemini_logger = logging.getLogger("gemini")

# Database logs
database_logger.setLevel(logging.WARNING)
database_logger.info("Database connection established")

database_logger.warning("Database connection is taking longer than expected")

# Gemini logs
gemini_logger.info("Gemini API request started")
gemini_logger.error("Gemini API request failed")
