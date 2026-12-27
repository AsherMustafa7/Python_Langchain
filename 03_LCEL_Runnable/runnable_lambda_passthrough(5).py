
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import (
    RunnableLambda,
    RunnablePassthrough
)


load_dotenv()


# STEP 1: Initialize the model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# STEP 2: Create an ordinary Python function

def calculate_topic_length(input_data: dict) -> int:
    programming_topic = input_data["programming_topic"]
    return len(programming_topic)


# STEP 3: Convert the Python function into a Runnable

topic_length_runnable = RunnableLambda(
    calculate_topic_length
)


# STEP 4: Create a prompt template

programming_prompt = PromptTemplate.from_template(
    """
    Explain the following programming topic:

    Topic: {programming_topic}

    Topic length: {t} characters.

    Keep the explanation beginner-friendly.
    """
)


# STEP 5: Create the output parser

string_parser = StrOutputParser()


# STEP 6: Prepare the input using RunnablePassthrough.assign()

prepare_input = RunnablePassthrough.assign(
    t=topic_length_runnable
)


# STEP 7: Build the complete chain

programming_chain = (
    prepare_input
    | programming_prompt
    | model
    | string_parser
)


# STEP 8: Invoke the chain

result = programming_chain.invoke(
    {
        "programming_topic": "Python decorators"
    }
)


# STEP 9: Display the result

print("\nProgramming Explanation:\n")
print(result)
