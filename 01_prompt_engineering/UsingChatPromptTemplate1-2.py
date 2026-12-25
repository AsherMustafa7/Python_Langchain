
from langchain_core.prompts import ChatPromptTemplate

customer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional customer support assistant.
        Analyse customer complaints and provide helpful responses.
        Keep your response clear and professional.
        """
    ),
    (
        "human",
        """
        Customer Name: {customer_name}
        Order ID: {order_id}
        Complaint: {complaint}

        Identify the complaint category and recommend an action.
        """
    )
])

formatted_messages = customer_prompt.format_messages(
    customer_name="Asher",
    order_id="ORD12345",
    complaint="My order has not arrived yet."
)
print("Formatted Messages:", formatted_messages)
print("-" * 50)
# the above will be very cluttered, so let's print each message separately
for message in formatted_messages:
    print(f"Role: {message.type}")
    print(f"Content: {message.content}")
    print("-" * 50)
