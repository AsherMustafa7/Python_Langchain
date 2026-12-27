
import asyncio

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


# STEP 5: Create an asynchronous function

async def explain_topic(programming_topic: str):

    result = await programming_chain.ainvoke(
        {
            "programming_topic": programming_topic
        }
    )

    print(f"\nTopic: {programming_topic}")
    print(result)


# STEP 6: Execute requests sequentially

async def execute_sequentially():

    print("\n===== ASYNCHRONOUS SEQUENTIAL EXECUTION =====")

    await explain_topic("Python decorators")

    await explain_topic("Python generators")

    await explain_topic("Python inheritance")


# STEP 7: Execute requests concurrently

async def execute_concurrently():

    print("\n===== ASYNCHRONOUS CONCURRENT EXECUTION =====")

    await asyncio.gather(
        explain_topic("Python decorators"),
        explain_topic("Python generators"),
        explain_topic("Python inheritance")
    )


# STEP 8: Main execution

async def main():

    await execute_sequentially()

    await execute_concurrently()


if __name__ == "__main__":
    asyncio.run(main())
