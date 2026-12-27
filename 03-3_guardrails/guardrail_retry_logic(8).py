
import logging
import time

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 3
BASE_DELAY = 1


class CustomerOrder(BaseModel):

    customer_name: str

    order_id: str = Field(
        min_length=5,
        description="Customer order identifier"
    )

    issue: str

    refund_requested: bool


model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

structured_model = model.with_structured_output(
    CustomerOrder,
    include_raw=True
)


def get_fallback_response():

    return {
        "success": False,
        "data": None,
        "message": "Unable to process your request. Please contact support."
    }


def extract_customer_order(customer_message):

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:

            logger.info(
                "Starting attempt %s of %s",
                attempt,
                MAX_ATTEMPTS
            )

            result = structured_model.invoke(customer_message)

            if result["parsing_error"] is not None:
                raise ValueError("Structured output validation failed")

            validated_order = result["parsed"]

            if validated_order is None:
                raise ValueError("No validated object was returned")

            logger.info("Structured output validated successfully")

            return {
                "success": True,
                "data": validated_order,
                "message": "Order information extracted successfully."
            }

        except Exception:

            logger.exception("Attempt %s failed", attempt)

            if attempt < MAX_ATTEMPTS:

                delay = BASE_DELAY * (2 ** (attempt - 1))

                logger.warning(
                    "Retrying after %s seconds...",
                    delay
                )

                time.sleep(delay)

            else:

                logger.error("All retry attempts exhausted")

    return get_fallback_response()


customer_message = """
Hi, I'm John. My order ORD12345 hasn't arrived.
I'd like a refund.
"""

response = extract_customer_order(customer_message)

print("\nApplication Result:")
print(response)

if response["success"]:
    print("\nCustomer:", response["data"].customer_name)
    print("Order ID:", response["data"].order_id)
else:
    print("\nFallback:", response["message"])
