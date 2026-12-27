

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


load_dotenv()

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


load_dotenv()

customer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional customer support assistant.

        Analyse customer complaints and provide helpful responses.
        Identify the complaint category, customer intent, sentiment,
        urgency, required action, and suggested response.
        """
    ),
    (
        "human",
        """
        Customer Name: {customer_name}
        Order ID: {order_id}
        Complaint: {complaint}
        """
    )
])

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

# Connect the Pydantic schema to the model
structured_model = model.with_structured_output(CustomerComplaint)

formatted_messages = customer_prompt.format_messages(
    customer_name="Asher",
    order_id="ORD12345",
    complaint="My order has not arrived yet."
)

# Get structured output
response = structured_model.invoke(formatted_messages)

print("Response:", response)
print("\nResponse type:", type(response))

print("\nComplaint Category:", response.complaint_category)
print("Sentiment:", response.sentiment.value)
print("Urgency:", response.urgency.value)

# ------------------------------------------------------------------------------------
# additional information 
structured_model2 = model.with_structured_output(CustomerComplaint, include_raw=True)

response2 = structured_model2.invoke(formatted_messages)

# {
#     "raw": AIMessage(...),
#     "parsed": CustomerComplaint(...),
#     "parsing_error": None
# }
print("*"*50)
print("*"*50)
print("Raw response:", response2["raw"])
print("*"*50)
print("Parsed object:", response2["parsed"])
print("Type of parsed object:", type(response2["parsed"]))
print("*"*50)
print("Parsing error:", response2["parsing_error"])