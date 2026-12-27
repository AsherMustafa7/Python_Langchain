from pathlib import Path

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage,
)
from langchain_core.tools import tool


load_dotenv()


# --------------------------------------------------
# 1. Temporary order database
# --------------------------------------------------

orders = {
    "ORD1001": {
        "order_id": "ORD1001",
        "status": "Delayed",
        "expected_delivery": "2026-12-24",
        "current_location": "Chennai Distribution Center",
    },
    "ORD1002": {
        "order_id": "ORD1002",
        "status": "Shipped",
        "expected_delivery": "2026-12-28",
        "current_location": "Bangalore Hub",
    },
}


# --------------------------------------------------
# 2. Define the tool
# --------------------------------------------------

@tool(response_format="content_and_artifact")
def check_order_status(order_id: str) -> tuple[str, dict]:
    """
    Retrieve the current status and location of a customer order.
    """

    order = orders.get(order_id)

    if order is None:
        return (
            f"No order found with ID {order_id}",
            {
                "found": False,
                "order_id": order_id,
            }
        )

    content = (
        f"Order {order_id} is {order['status']}. "
        f"Expected delivery: {order['expected_delivery']}. "
        f"Current location: {order['current_location']}."
    )

    artifact = {
        "found": True,
        "order_id": order["order_id"],
        "status": order["status"],
        "expected_delivery": order["expected_delivery"],
        "current_location": order["current_location"],
    }

    return content, artifact


# --------------------------------------------------
# 3. Load the external skill instructions
# --------------------------------------------------

skill_path = Path(__file__).with_name(
    "order_support_instructions(2).txt"
)

skill_instructions = skill_path.read_text(encoding="utf-8")


# --------------------------------------------------
# 4. Initialize Gemini
# --------------------------------------------------

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

# Make the tool available to Gemini
model_with_tools = model.bind_tools([check_order_status])


# --------------------------------------------------
# 5. Prepare the conversation
# --------------------------------------------------

messages = [
    SystemMessage(content=skill_instructions),
    HumanMessage(content="Where is my order ORD1001?")
]

# --------------------------------------------------
# 6. Ask Gemini to process the request
# --------------------------------------------------

ai_message = model_with_tools.invoke(messages)

print("Gemini tool calls:")
print(ai_message.tool_calls)


# --------------------------------------------------
# 7. Execute the requested tools manually
# --------------------------------------------------

if not ai_message.tool_calls:
    print("\nGemini did not request a tool.")
    print("Response:", ai_message.content)

else:

    # Add Gemini's tool request to conversation history
    messages.append(ai_message)

    for tool_call in ai_message.tool_calls:

        if tool_call["name"] == "check_order_status":

            tool_result = check_order_status.invoke(
                tool_call
            )

            # Add the tool response to conversation history
            messages.append(
                ToolMessage(
                    content=tool_result.content,
                    artifact=tool_result.artifact,
                    tool_call_id=tool_call["id"]
                )
            )


    # --------------------------------------------------
    # 8. Ask Gemini to generate the final response
    # --------------------------------------------------

    final_response = model_with_tools.invoke(messages)

    print("\nFinal response:")
    print(final_response.content)