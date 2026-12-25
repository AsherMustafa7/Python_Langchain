from pydantic import BaseModel

class CustomerComplaint(BaseModel):
    complaint_category: str
    customer_intent: str
    sentiment: str
    urgency: str | None = None # we can have optionals as well so if you dont provide urgency it will be None
    required_action: str
    suggested_response: str


complaint = CustomerComplaint(
    complaint_category="Shipping & Delivery",
    customer_intent="To inquire about delayed order",
    sentiment="Neutral",
    urgency="Medium",
    required_action="Check courier tracking status",
    suggested_response="We apologize for the delay."
)

print(complaint)

print("\nComplaint Category:", complaint.complaint_category)
print("Sentiment:", complaint.sentiment)
print("Urgency:", complaint.urgency)