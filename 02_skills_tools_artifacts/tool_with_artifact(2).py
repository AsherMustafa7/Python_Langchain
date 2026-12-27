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

    c = (
        f"Order {order_id} is {order['status']}. "
        f"Expected delivery: {order['expected_delivery']}. "
        f"Current location: {order['current_location']}."
    )

    a = {
        "found": True,
        "order_id": order["order_id"],
        "status": order["status"],
        "expected_delivery": order["expected_delivery"],
        "current_location": order["current_location"],
    }

    return c, a


# Execute the tool manually
result = check_order_status.invoke({"order_id": "ORD1001"})

print("Human-readable content:")
print(result.content)

print("\nStructured artifact:")
print(result.artifact)