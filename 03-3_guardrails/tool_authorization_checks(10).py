
# Mock order database
orders = {
    "ORD1001": {
        "customer_id": "customer_001",
        "status": "Shipped"
    },
    "ORD1002": {
        "customer_id": "customer_002",
        "status": "Processing"
    },
    "ORD1003": {
        "customer_id": "customer_001",
        "status": "Processing"
    }
}


# Simulated authenticated customer
authenticated_customer_id = "customer_001"


def cancel_order(order_id, authenticated_customer_id):

    # Step 1: Check whether the order exists
    if order_id not in orders:
        return "Error: Order does not exist."

    order = orders[order_id]

    # Step 2: Verify ownership
    if order["customer_id"] != authenticated_customer_id:
        return "Error: You are not authorized to cancel this order."

    # Step 3: Check whether cancellation is allowed
    if order["status"] != "Processing":
        return "Error: This order cannot be cancelled."

    # Step 4: Perform cancellation
    order["status"] = "Cancelled"

    return f"Order {order_id} has been cancelled successfully."


# Test 1: Customer cancels their own order
result = cancel_order("ORD1003", authenticated_customer_id)
print("Test 1:", result)


# Test 2: Customer tries to cancel someone else's order
result = cancel_order("ORD1002", authenticated_customer_id)
print("Test 2:", result)


# Test 3: Customer tries to cancel a shipped order
result = cancel_order("ORD1001", authenticated_customer_id)
print("Test 3:", result)
