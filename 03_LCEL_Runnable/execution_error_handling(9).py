
import asyncio

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)

programming_prompt = PromptTemplate.from_template(
    """
    Explain the Python concept "{programming_topic}"
    in simple language.
    Give a detailed explanation with an example.
    """
)

string_parser = StrOutputParser()

programming_chain = programming_prompt | model | string_parser


async def stream_topic(programming_topic: str):

    print(f"\n===== Streaming: {programming_topic} =====\n")

    async for response_chunk in programming_chain.astream(
        {"programming_topic": programming_topic}
    ):
        print(response_chunk, end="", flush=True)

    print("\n\nStreaming completed.")


async def main():
    print("----------------BEFOREEEEEEEEEEEEEEEEE---------------------------------------")
    task1= asyncio.create_task(stream_topic("Python generators"))
    for i in range(5):
        print(f"Progress: {i}/5")
        print("----------------After---------------------------------------")
        await asyncio.sleep(1)
    
    await task1


if __name__ == "__main__":
    asyncio.run(main())
