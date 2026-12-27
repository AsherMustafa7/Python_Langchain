
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
# the output parser import
from langchain_core.output_parsers import StrOutputParser

stringoutparser = StrOutputParser()
load_dotenv()

# Initialize Gemini with an output token limit
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60,
    max_tokens=80,
)

prompt = "Explain Python decorators in simple terms with one example."

response = model.invoke(prompt)

# Display the response
print("Response:")
print(response.content)

print("-" * 50)

# Inspect token usage
print("\nToken Usage Metadata:")
print(response.usage_metadata)

if response.usage_metadata:
    print("\nToken Breakdown:")
    print(f"Input tokens:  {response.usage_metadata.get('input_tokens')}")
    print(f"Output tokens: {response.usage_metadata.get('output_tokens')}")
    print(f"Total tokens:  {response.usage_metadata.get('total_tokens')}")

print("-" * 50)

# Inspect why generation stopped
print("\nResponse Metadata:")
print(response.response_metadata)
print("-" * 50)
# passing the response to the output parser to check if it was truncated
parsed_response = stringoutparser.parse(response.content[0]["text"])
print("\nParsed Response:", parsed_response)
