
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


# STEP 2: Create the prompt template

programming_prompt = PromptTemplate.from_template(
    """
    You are an experienced programming instructor.

    Explain the following programming concept:
    {programming_topic}

    Include:
    1. It should one be A simple definition in one line please.
    2. A only one line response, nothing else is required.

    Keep the explanation beginner-friendly.
    """
)


# STEP 3: Create an output parser

string_parser = StrOutputParser()


# STEP 4: Connect everything using LCEL

programming_chain = (
    programming_prompt
    | model
    | string_parser
)


# STEP 5: Invoke the complete chain

result = programming_chain.invoke(
    {
        "programming_topic": "Python decorators"
    }
)


# STEP 6: Display the result

print("\nProgramming Explanation:\n")
print(result)
