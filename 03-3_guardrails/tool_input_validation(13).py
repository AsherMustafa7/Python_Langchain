
import re

orders = {
    "ORD1001": "Processing",
    "ORD1002": "Shipped",
    "ORD1003": "Delivered"
}


def check_order_status(order_id):

    # Step 1: Check input type
    if not isinstance(order_id, str):
        return "Error: Order ID must be a string."

    # Step 2: Remove surrounding whitespace
    order_id = order_id.strip()

    # Step 3: Check empty input
    if not order_id:
        return "Error: Order ID cannot be empty."

    # Step 4: Validate order ID format
    if not re.fullmatch(r"ORD\d{4}", order_id):
        return "Error: Invalid order ID format."

    # Step 5: Check whether the order exists
    if order_id not in orders:
        return "Error: Order not found."

    # Step 6: Return order status
    return f"Order status: {orders[order_id]}"


# Test cases
test_order_ids = [
    "ORD1001",
    "ORD1002",
    "ORD9999",
    "",
    "   ",
    "123",
    "ORD1001; DROP TABLE orders",
    12345,
    None
]

for test_order_id in test_order_ids:
    print(f"Input: {test_order_id!r}")
    print(check_order_status(test_order_id))
    print("-" * 50)
