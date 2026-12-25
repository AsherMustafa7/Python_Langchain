
def create_customer_prompt(complaint: str) -> str:
    prompt = f"""
        You are a professional customer support classification assistant.

        OBJECTIVE:
        Classify the customer's complaint into one of the following categories:
        - Delivery
        - Payment
        - Product Quality
        - Refund

        EXAMPLES:

        Example 1:
        Complaint: My order was supposed to arrive yesterday, but it hasn't arrived.
        Category: Delivery

        Example 2:
        Complaint: I was charged twice for the same order.
        Category: Payment

        Example 3:
        Complaint: The headphones I received are not working.
        Category: Product Quality

        EXAMPLES END.

        CUSTOMER COMPLAINT:
        {complaint}

        INSTRUCTIONS:
        1. Identify the complaint category.
        2. Explain why the complaint belongs to that category.
        3. Identify the customer's intent.
        4. Suggest the next appropriate action.

        CONSTRAINTS:
        - Select only one category from the four provided.
        - Do not invent customer details or order IDs.
        - If the information is insufficient, mention it explicitly.

        OUTPUT FORMAT:
        Category:
        Reason:
        Customer Intent:
        Recommended Action:
        """
    return prompt


customer_complaint = """
I returned my shoes two weeks ago, but I still haven't received my money.
"""

prompt = create_customer_prompt(customer_complaint)

print(prompt)
