from enum import Enum
from pydantic import BaseModel,Field,ConfigDict

class SentimentEnum(str, Enum):
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"
    
class UrgencyEnum(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    
class CustomerComplaint(BaseModel):
    model_config = ConfigDict(extra="forbid")
    complaint_category: str = Field(min_length=3, max_length=50)
    customer_intent: str = Field(min_length=5)
    sentiment: SentimentEnum
    urgency: UrgencyEnum
    required_action: str
    suggested_response: str
    
json_data = """
{
    "complaint_category": "Shipping & Delivery",
    "customer_intent": "Ask about delayed delivery",
    "sentiment": "Negative",
    "urgency": "High",
    "required_action": "Check courier tracking",
    "suggested_response": "We apologize for the delay."
}
"""

complaint = CustomerComplaint.model_validate_json(json_data)

print("complaint:", complaint)
print("-"*50)
print("Type of complaint:",type(complaint))
print("-"*50)
print(complaint.sentiment.value)
print("complaint catagory: ",complaint.complaint_category)


Back_to_Json= complaint.model_dump_json()
print("Back_to_Json:", Back_to_Json)
print("type of Back_to_Json: ",type(Back_to_Json))

