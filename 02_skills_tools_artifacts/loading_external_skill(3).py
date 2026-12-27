from pathlib import Path

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage


load_dotenv()


# Load the external skill instructions
skill_path = Path(__file__).with_name(
    "order_support_instructions(1).txt"
)

skill_instructions = skill_path.read_text(encoding="utf-8")


# Initialize Gemini
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# Provide the skill instructions to Gemini
messages = [
    SystemMessage(content=skill_instructions),
    HumanMessage(
        content="A customer wants to know the status of their order."
    )
]


response = model.invoke(messages)

print("Gemini response:")
print(response.content)