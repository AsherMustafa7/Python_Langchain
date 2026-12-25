
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate



# Load environment variables from .env
load_dotenv()


def inspect_response(response: BaseMessage):
    print("Content:", response.content)
    print("-" * 50)
    print("Response Metadata:", response.response_metadata)
    print("-" * 50)
    print("Usage Metadata:", response.usage_metadata)
    print("-" * 50)
    print("Response ID:", response.id)
    print("-" * 50)
    print("Tool Calls:", response.tool_calls)
    print("-" * 50)
    print("Invalid Tool Calls:", response.invalid_tool_calls)
    print("-" * 50)
    print("Additional Kwargs:", response.additional_kwargs)
    print("-" * 50)
    print("RESPONSE CONTENT BLOCKS:**************************************************************************************")
    for block in response.content:
        if block["type"] == "text":
            print(block["text"])
    
    
    
# 1. Initialize Gemini
# from langchain_google_genai import ChatGoogleGenerativeAI
# model = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite",
#     max_retries=0,
#     timeout=60
# )

# Another Way of Initializing Gemini
from langchain.chat_models import init_chat_model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

# 2. Create the prompt template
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

# 3. Insert customer information into the prompt
formatted_messages = customer_prompt.format_messages(
    customer_name="Asher",
    order_id="ORD12345",
    complaint="My order has not arrived yet."
)

# 4. Send messages to Gemini
response = model.invoke(formatted_messages)
#print("Response received!")
# 5. Display Gemini's response
print("-"*50)
print("\n--- RESPONSE INSPECTION ---")
inspect_response(response)

print("-"*100)

# you may make configurations to be on
model2 = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    configurable_fields=("model",)
)
response2 = model2.invoke(
    "Explain Python decorators.",
    config={
        "configurable": {
            "model": "google_genai:gemini-3.1-flash-lite"
        }
    }
)
print("Response received!")
inspect_response(response2)





