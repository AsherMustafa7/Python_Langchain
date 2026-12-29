
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=10
)


try:
    print("Sending request to Gemini...")

    response = model.invoke(
        "Explain how exception handling works in Python."
    )

    print("\nLLM Response:")
    print(response.content)


except Exception as error:

    exception_name = type(error).__name__

    if "Timeout" in exception_name or "Deadline" in exception_name:
        print("\nLLM request timed out!")

    else:
        print("\nAn unexpected error occurred!")

    print("Exception type:", exception_name)
    print("Error details:", error)


finally:
    print("\nLLM request execution completed.")
