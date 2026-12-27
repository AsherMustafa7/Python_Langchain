
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser


load_dotenv()


# STEP 1: Initialize the model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# STEP 2: Create the prompt

programming_prompt = PromptTemplate.from_template(
    """
    Explain the Python concept "{programming_topic}"
    in simple language.

    Keep your explanation within three sentences.
    """
)


# STEP 3: Create the output parser

string_parser = StrOutputParser()


# STEP 4: Build the chain

programming_chain = (
    programming_prompt
    | model
    | string_parser
)


# STEP 5: Execute using invoke()

print("\n===== INVOKE =====\n")

single_result = programming_chain.invoke(
    {
        "programming_topic": "Python decorators"
    }
)

print(single_result)


# STEP 6: Prepare multiple inputs

programming_topics = [
    {"programming_topic": "Python generators"},
    {"programming_topic": "Python list comprehensions"},
    {"programming_topic": "Python inheritance"}
]


# STEP 7: Execute using batch()

print("\n===== BATCH =====\n")

multiple_results = programming_chain.batch(
    programming_topics,
    config={"max_concurrency": 2}
)


# STEP 8: Display all results

for index, explanation in enumerate(multiple_results, start=1):
    print(f"\nExplanation {index}:")
    print(explanation)
