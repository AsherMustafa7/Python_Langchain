from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate

from enum import Enum
from pydantic import BaseModel


class SentimentEnum(str, Enum):
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"

class UrgencyEnum(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class CustomerComplaint(BaseModel):
    complaint_category: str
    customer_intent: str
    sentiment: SentimentEnum
    urgency: UrgencyEnum
    required_action: str
    suggested_response: str

load_dotenv()

def outputparser(response: BaseMessage):
    """
    Function to parse the output from Gemini's response.
    """
    for block in response.content:
        if block["type"] == "text":
            print("Parsed Output:", block["text"])
            
    
customer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional customer support assistant.

        Analyse customer complaints and provide helpful responses.

        Return your response strictly in JSON format with these fields:
        {{
            "complaint_category": "string",
            "customer_intent": "string",
            "sentiment": "Positive, Negative, or Neutral",
            "urgency": "Low, Medium, or High",
            "required_action": "string",
            "suggested_response": "string"
        }}
        Do not include Markdown code fences or additional text
        outside the JSON object.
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

formatted_messages1 = customer_prompt.format_messages(
    customer_name="Asher",
    order_id="ORD12345",
    complaint="My order has not arrived yet."
)


model1 = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

response1 = model1.invoke(formatted_messages1)
# printing the response content blocks
outputparser(response1)

Python_object_complaint = CustomerComplaint.model_validate_json(response1.content[0]["text"])
print("Python_object_complaint:", Python_object_complaint)
print("type of Python_object_complaint:",type(Python_object_complaint))


