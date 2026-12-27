
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool

load_dotenv()


# Simulated order database
orders = {
    "ORD1001": {
        "customer_id": "customer_001",
        "status": "Processing"
    }
}


# Trusted application context
authenticated_customer_id = "customer_001"


# Step 1: Define the tool
@tool
def cancel_order(order_id: str) -> str:
    """Request cancellation of a customer's order."""

    return f"Cancellation requested for order {order_id}."


# Step 2: Initialize Gemini
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

model_with_tools = model.bind_tools([cancel_order])


# Step 3: Ask the model to process the request
user_message = "Please cancel order ORD1001."

response = model_with_tools.invoke(user_message)


# Step 4: Inspect the model's tool request
if response.tool_calls:

    for tool_call in response.tool_calls:

        if tool_call["name"] == "cancel_order":

            order_id = tool_call["args"]["order_id"]

            print("Cancellation requested for:", order_id)

            # Step 5: Verify authorization
            if order_id not in orders:
                print("Rejected: Order does not exist.")
                continue

            order = orders[order_id]

            if order["customer_id"] != authenticated_customer_id:
                print("Rejected: Unauthorized operation.")
                continue

            if order["status"] != "Processing":
                print("Rejected: Order cannot be cancelled.")
                continue

            # Step 6: Ask for human approval
            approval = input(
                f"Approve cancellation of {order_id}? (yes/no): "
            )

            if approval.strip().lower() != "yes":
                print("Cancellation rejected by customer.")
                continue

            # Step 7: Execute the operation
            order["status"] = "Cancelled"

            print("Order cancelled successfully.")

else:
    print("The model did not request a tool.")

print("Final order status:", orders["ORD1001"]["status"])
