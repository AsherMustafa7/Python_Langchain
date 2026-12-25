from pydantic import BaseModel, Field, ConfigDict


class CustomerComplaint(BaseModel):
    model_config = ConfigDict(extra="ignore") # The model_config is not a normal attribute, it is a 
    # special configuration for the Pydantic model. It tells Pydantic how to handle extra 
    # fields that are not defined in the model. In this case, we are telling it to ignore 
    # any extra fields that are provided when creating an instance of the model.
    # model_config = ConfigDict(extra="forbid") # This will raise an error if any extra fields are provided that are not defined in the model
    # model_config = ConfigDict(extra="allow") # This will allow extra fields to be included in the model without raising an error
    complaint_category: str = Field(min_length=3, max_length=50)
    customer_intent: str = Field(min_length=5)
    sentiment: str
    urgency: str | None = None
    


complaint = CustomerComplaint(
    complaint_category="Shipping & Delivery",
    customer_intent="To inquire about delayed order",
    sentiment="Neutral",
    urgency="Medium",
    required_action="Check courier tracking status",
    suggested_response="We apologize for the delay."
)

print(complaint)
print(CustomerComplaint.model_config) # This will print the model configuration, including the extra field handling strategy.

print("\nComplaint Category:", complaint.complaint_category)
print("Sentiment:", complaint.sentiment)
print("Urgency:", complaint.urgency)