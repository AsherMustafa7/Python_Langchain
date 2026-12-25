
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    max_retries=0,
    timeout=360
)

print("Sending request to Gemini through LangChain...")

response = model.invoke("Reply with exactly: LangChain connection successful.")

print("Response received!")
print(response.content)
print("\nToken Usage:")
print(response.usage_metadata)
