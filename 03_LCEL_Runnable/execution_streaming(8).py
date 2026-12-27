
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


print("\n===== SYNCHRONOUS STREAMING =====\n")

for response_chunk in programming_chain.stream(
    {"programming_topic": "Python decorators"}
):
    print(response_chunk, end="", flush=True)

print("\n\nStreaming completed.")
