
orders = {
    "ORD1001": {
        "customer_id": "customer_001",
        "status": "Processing"
    }
}

authenticated_customer_id = "customer_001"


def cancel_order(order_id, authenticated_customer_id):

    # Step 1: Verify order existence
    if order_id not in orders:
        return "Error: Order does not exist."

    order = orders[order_id]

    # Step 2: Verify ownership
    if order["customer_id"] != authenticated_customer_id:
        return "Error: Unauthorized operation."

    # Step 3: Verify cancellation eligibility
    if order["status"] != "Processing":
        return "Error: Order cannot be cancelled."

    # Step 4: Request explicit confirmation
    confirmation = input(
        f"Are you sure you want to cancel {order_id}? (yes/no): "
    )

    if confirmation.strip().lower() != "yes":
        return "Cancellation aborted by customer."

    # Step 5: Execute the operation
    order["status"] = "Cancelled"

    return f"Order {order_id} cancelled successfully."


result = cancel_order("ORD1001", authenticated_customer_id)

print(result)
print("Current order status:", orders["ORD1001"]["status"])
