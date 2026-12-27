from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
)
from langchain_core.messages.utils import trim_messages

load_dotenv()

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60,
)

# Create a conversation history
messages = [
    SystemMessage(content="You are a helpful Python tutor."),

    HumanMessage(content="What is Python?"),
    AIMessage(content="Python is a high-level programming language."),

    HumanMessage(content="What are Python variables?"),
    AIMessage(content="Variables store references to values."),

    HumanMessage(content="What are Python functions?"),
    AIMessage(content="Functions are reusable blocks of code."),

    HumanMessage(content="What are Python decorators?"),
    AIMessage(content="Decorators add functionality to existing functions."),
]

# Display original conversation
print("Original message count:", len(messages))

# Trim the conversation
trimmed_messages = trim_messages(
    messages,
    max_tokens=40,
    token_counter=model.get_num_tokens_from_messages,
    strategy="last",
    include_system=True,
    start_on="human",
)

# Display trimmed conversation
print("\nTrimmed message count:", len(trimmed_messages))

print("\nTrimmed conversation:")

for message in trimmed_messages:
    print(f"{message.type}: {message.content}")

new_user_message = HumanMessage(
    content="Can you show me a practical Python decorator example?"
)
# we need to create a new user message to send to the model, otherwise it will end on an AI message and the model will throw an error.
final_messages = trimmed_messages + [new_user_message]
for message in final_messages:
    print(f"{message.type}: {message.content}")
# Send the trimmed conversation to Gemini
response = model.invoke(final_messages)

print("\nModel response:")
print(response.content)

print("\nToken usage:")
print(response.usage_metadata)

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
)

load_dotenv()

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60,
)

# Create an older conversation
conversation_history = [
    HumanMessage(content="My name is Alex."),
    AIMessage(content="Hello Alex! How can I help you?"),

    HumanMessage(content="I ordered a laptop last week."),
    AIMessage(content="I can help you with your order."),

    HumanMessage(content="My order ID is ORD-1025."),
    AIMessage(content="Thank you. I have your order ID."),

    HumanMessage(content="The delivery is delayed."),
    AIMessage(content="I'm sorry about the delay."),

    HumanMessage(content="I would prefer a refund."),
    AIMessage(content="I understand your preference for a refund."),
]

# Inspect original conversation
print("Original message count:", len(conversation_history))

# Ask Gemini to summarize the conversation
summary_prompt = [
    SystemMessage(
        content=(
            "You are a conversation summarizer. "
            "Extract important facts, names, identifiers, "
            "problems, and user preferences. "
            "Keep the summary concise and factual. "
            "Do not invent information."
        )
    ),
    HumanMessage(
        content=(
            "Summarize this conversation:\n\n"
            + "\n".join(
                f"{message.type}: {message.content}"
                for message in conversation_history
            )
        )
    ),
]

summary_response = model.invoke(summary_prompt)

conversation_summary = summary_response.content

print("\nConversation Summary:")
print(conversation_summary)
print("Conversation type:", type(conversation_summary))
# Create a compact conversation using the summary
new_user_message = HumanMessage(
    content="Can you remind me of my order ID and preferred resolution?"
)

messages_for_next_request = [
    SystemMessage(
        content="You are a helpful customer support assistant."
    ),
    SystemMessage(
        content=f"Previous conversation summary:\n{conversation_summary}"
    ),
    new_user_message,
]

# Send summary and new question to Gemini
final_response = model.invoke(messages_for_next_request)

print("\nResponse using summarized history:")
print(final_response.content)

print("\nSummary generation token usage:")
print(summary_response.usage_metadata)

print("\nFinal response token usage:")
print(final_response.usage_metadata)
