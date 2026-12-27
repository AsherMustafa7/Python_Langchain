
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

load_dotenv()


# Step 1: Define the expected output structure
class CustomerOrder(BaseModel):

    customer_name: str

    order_id: str = Field(
        min_length=5,
        description="Unique customer order identifier"
    )

    issue: str

    refund_requested: bool


# Step 2: Initialize Gemini
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# Step 3: Attach the structured output schema
structured_model = model.with_structured_output(
    CustomerOrder,
    include_raw=True
)


# Step 4: Provide the customer message
customer_message = """
Hi, I'm John. My order ORD12345 hasn't arrived.
I'd like a refund.
"""


# Step 5: Invoke the model
result = structured_model.invoke(
    customer_message
)


# Step 6: Inspect the result
print("Raw response:")
print(result["raw"])

print("\nParsed response:")
print(result["parsed"])

print("\nParsing error:")
print(result["parsing_error"])


# Step 7: Use the validated object
validated_order = result["parsed"]

if validated_order is not None:

    print("\nCustomer:", validated_order.customer_name)
    print("Order ID:", validated_order.order_id)
    print("Issue:", validated_order.issue)
    print("Refund requested:", validated_order.refund_requested)

else:
    print("\nCould not obtain a valid structured response.")
