
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import RunnableParallel


load_dotenv()


# STEP 1: Initialize the model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    max_retries=0,
    timeout=60
)


# STEP 2: Create the first prompt

explanation_prompt = PromptTemplate.from_template(
    """
    Explain the following programming topic in simple language strictly in one line:

    {programming_topic}

    Include a definition and a practical example. Include only one line explaintion and nothing else is needed.
    """
)


# STEP 3: Create the second prompt

interview_prompt = PromptTemplate.from_template(
    """
    Generate three important interview questions
    about the following programming topic:

    {programming_topic}

    Provide three question, strictly one line question, and nothing else. 
    """
)


# STEP 4: Create the output parser

string_parser = StrOutputParser()


# STEP 5: Create individual chains

explanation_chain = (
    explanation_prompt
    | model
    | string_parser
)

interview_chain = (
    interview_prompt
    | model
    | string_parser
)


# STEP 6: Execute both chains in parallel

parallel_chain = RunnableParallel(
    e=explanation_chain,
    i=interview_chain
)


# STEP 7: Invoke the parallel chain

result = parallel_chain.invoke(
    {
        "programming_topic": "Python decorators"
    }
)


# STEP 8: Display the results

print("\n===== TOPIC EXPLANATION =====\n")
print(result["e"])

print("\n===== INTERVIEW QUESTIONS =====\n")
print(result["i"])
