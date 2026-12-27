
from langchain_core.prompts import PromptTemplate


customer_prompt = PromptTemplate.from_template(
        """
    You are a professional customer support assistant.

    Customer Name: {customer_name}
    Order ID: {order_id}
    Complaint: {complaint}

    Task:
    1. Understand the customer's complaint.
    2. Identify the complaint category.
    3. Suggest an appropriate action.
    4. Write a response using a {tone} tone.

    Return the result in a clearly organised format.
    """
)


print(customer_prompt.input_variables)

formatted_prompt = customer_prompt.format(
    customer_name="Asher",
    order_id="ORD12345",
    complaint="My order has not arrived yet.",
    tone="professional"
)

print(formatted_prompt)
