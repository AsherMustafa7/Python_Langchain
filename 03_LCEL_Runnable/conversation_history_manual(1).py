
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
)

load_dotenv()


# --------------------------------------------------
# 1. Initialize Gemini
# --------------------------------------------------

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# --------------------------------------------------
# 2. Create conversation history
# --------------------------------------------------

messages = [
    SystemMessage(
        content="You are a helpful mathematical assistant."
    )
]


# --------------------------------------------------
# 3. First interaction
# --------------------------------------------------

first_question = HumanMessage(
    content="What is 5 multiplied by 2?"
)

messages.append(first_question)

first_response = model.invoke(messages)

print("First response:")
print(first_response.content)


# Store Gemini's response in conversation history
messages.append(first_response)


# --------------------------------------------------
# 4. Second interaction
# --------------------------------------------------

second_question = HumanMessage(
    content="Add 10 to the previous answer."
)

messages.append(second_question)

second_response = model.invoke(messages)

print("\nSecond response:")
print(second_response.content)


# Store the second response too
messages.append(second_response)


# --------------------------------------------------
# 5. Display complete conversation history
# --------------------------------------------------

print("\nComplete conversation history:")

for m in messages:
    print(f"\n{m.type.upper()}:")
    print(m.content)
