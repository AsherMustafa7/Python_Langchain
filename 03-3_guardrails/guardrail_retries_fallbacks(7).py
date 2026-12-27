
import logging

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# Step 1: Define the expected structure
class CustomerOrder(BaseModel):

    customer_name: str

    order_id: str = Field(
        min_length=5,
        description="Customer order identifier"
    )

    issue: str

    refund_requested: bool


# Step 2: Initialize Gemini
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

structured_model = model.with_structured_output(
    CustomerOrder,
    include_raw=True
)


# Step 3: Define the fallback
def get_fallback_response():

    return {
        "success": False,
        "data": None,
        "message": (
            "We are unable to process your request right now. "
            "Please contact customer support."
        )
    }


# Step 4: Define the main operation
def extract_customer_order(customer_message):

    try:

        logger.info("Sending request to Gemini")

        result = structured_model.invoke(customer_message)

        # Check whether parsing succeeded
        if result["parsing_error"] is not None:

            logger.error(
                "Structured output parsing failed: %s",
                result["parsing_error"]
            )

            return get_fallback_response()

        validated_order = result["parsed"]

        if validated_order is None:

            logger.error("Gemini returned no validated object")

            return get_fallback_response()

        logger.info("Structured output validated successfully")

        return {
            "success": True,
            "data": validated_order,
            "message": "Order information extracted successfully."
        }

    except Exception:

        logger.exception("Gemini request failed")

        return get_fallback_response()


# Step 5: Test the application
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
