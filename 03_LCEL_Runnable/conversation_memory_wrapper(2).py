
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

from langchain_core.chat_history import (
    InMemoryChatMessageHistory,
)

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
)

from langchain_core.runnables.history import (
    RunnableWithMessageHistory,
)

load_dotenv()

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

# 1. Create the prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant. "
            "Use the conversation history to understand "
            "the user's follow-up questions."
        ),

        MessagesPlaceholder(
            variable_name="h"
        ),

        (
            "human",
            "{q}"
        ),
    ]
)

# 2. Connect the prompt and model
chain = prompt | model

# 3. Create a dictionary to store session histories
store = {}


# 4. Retrieve or create conversation history
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


# 5. Wrap the chain with message history
chain_with_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="q",
    history_messages_key="h"
)

# 6. Configure the session
config = {
    "configurable": {
        "session_id": "customer_001"
    }
}

# 7. First interaction
response1 = chain_with_history.invoke(
    {
        "q": "My name is Asher. Remember it."
    },
    config=config
)

print("First response:")
print(response1.content)


# 8. Second interaction
response2 = chain_with_history.invoke(
    {
        "q": "What is my name?"
    },
    config=config
)

print("\nSecond response:")
print(response2.content)


# 9. Display stored conversation history
print("\nStored conversation history:")

history = get_session_history("customer_001")

for message in history.messages:
    print(f"\n{message.type.upper()}:")
    print(message.content)


# 10. Create a different session
new_config = {
    "configurable": {
        "session_id": "customer_002"
    }
}

response3 = chain_with_history.invoke(
    {
        "q": "What is my name?"
    },
    config=new_config
)

print("\nResponse from a different session:")
print(response3.content)
