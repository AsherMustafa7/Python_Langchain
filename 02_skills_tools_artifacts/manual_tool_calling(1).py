from langchain_core.tools import tool


# Temporary order database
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


# Convert a Python function into a LangChain tool
@tool
def check_order_status(order_id: str) -> str:
    """
    Retrieve the current status and location of a customer order.
    """

    order = orders.get(order_id)

    if order is None:
        return f"No order found with ID {order_id}"

    return (
        f"Order ID: {order['order_id']}\n"
        f"Status: {order['status']}\n"
        f"Expected Delivery: {order['expected_delivery']}\n"
        f"Current Location: {order['current_location']}"
    )


# Execute the tool manually
result = check_order_status.invoke({"order_id": "ORD1001"})

print("Tool result:")
print(result)