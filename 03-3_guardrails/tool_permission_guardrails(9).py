
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()


# Tool 1: Check order status
@tool
def check_order_status(order_id: str) -> str:
    """Check the current status of a customer's order."""

    return f"Order {order_id} is currently in transit."


# Tool 2: Cancel order
@tool
def cancel_order(order_id: str) -> str:
    """Cancel a customer's order."""

    return f"Order {order_id} has been cancelled."


# Initialize Gemini
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# Give the model access ONLY to the order-status tool
model_with_tools = model.bind_tools(
    [check_order_status]
)


print("Available tools:")

for available_tool in [check_order_status]:
    print(available_tool.name)
