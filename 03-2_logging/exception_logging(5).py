
import logging

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create a custom logger
logger = logging.getLogger("exception_demo")
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
# filehander
file_handler = logging.FileHandler("03-2_logging/exception.log", encoding="utf-8")
file_handler.setLevel(logging.ERROR)
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

def divide_numbers(first_number, second_number):
    logger.info("Starting division operation")

    try:
        result = first_number / second_number

        logger.info("Division completed successfully")

        return result

    except ZeroDivisionError:
        logger.exception("Cannot divide a number by zero")
        return None


# Successful operation
result = divide_numbers(10, 2)
print("Result:", result)

print("-" * 60)

# Failed operation
result = divide_numbers(10, 0)
print("Result:", result)
