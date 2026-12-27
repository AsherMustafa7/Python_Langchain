
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load the API key from the .env file
load_dotenv()

# Initialize the Gemini model
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60,
)

# Send a prompt to the model
prompt = "Explain Python decorators in simple terms with one example."

response = model.invoke(prompt)

# Display the model's response
print("Response:")
print(response.content)
print("-" * 50)
# Inspect token usage
print("\nToken Usage Metadata:")
print(response.usage_metadata)
print("-" * 50)
# Extract individual token counts
if response.usage_metadata:
    input_token_count = response.usage_metadata.get("input_tokens")
    print("-" * 50)
    output_token_count = response.usage_metadata.get("output_tokens")
    print("-" * 50)
    total_token_count = response.usage_metadata.get("total_tokens")
    print("-" * 50)

    print("\nToken Breakdown:")
    print("-" * 50)
    print(f"Input tokens:  {input_token_count}")
    print("-" * 50)
    print(f"Output tokens: {output_token_count}")
    print("-" * 50)
    print(f"Total tokens:  {total_token_count}")
    print("-" * 50)
else:
    print("Token usage metadata is not available.")
