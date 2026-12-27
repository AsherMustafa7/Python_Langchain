from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables from .env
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
            "sentiment": "string",
            "urgency": "string",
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


# converting the response from JSON to a Python dictionary
import json
parsed_data_dict = json.loads(response1.content[0]["text"])
print("\nParsed Data Dictionary:", parsed_data_dict)

print("-"*50)

print(response1.content)