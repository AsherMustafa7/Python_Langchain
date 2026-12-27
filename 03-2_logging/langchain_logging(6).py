
import logging
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create a custom logger
logger = logging.getLogger("gemini_application")


def ask_gemini(user_question):

    logger.info("Received a user question")

    try:
        # Initialize the model
        logger.info("Initializing Gemini model")

        model = init_chat_model(
            "google_genai:gemini-3.5-flash-lite",
            max_retries=0,
            timeout=60,
        )

        # Send the question
        logger.info("Sending request to Gemini")

        response = model.invoke(user_question)

        logger.info("Gemini response received successfully")

        # Log token usage
        if response.usage_metadata:
            logger.info(
                "Token usage: %s",
                response.usage_metadata
            )

        return response.content

    except Exception:
        logger.exception("Gemini request failed")
        return None


# Execute the application
question = "Explain Python decorators with a simple example."

logger.info("Application started")

answer = ask_gemini(question)

if answer is not None:
    print("\nGemini Response:")
    print(answer)
else:
    print("\nUnable to generate a response.")

logger.info("Application finished")
