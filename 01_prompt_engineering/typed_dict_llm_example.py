
import json
from typing import TypedDict

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


# 1. Load environment variables from .env
load_dotenv()


# 2. Define the expected dictionary structure
class Student(TypedDict):
    name: str
    department: str
    year: int
    cgpa: float
    subjects: dict[str, int]


# 3. Create student data
student_data: Student = {
    "name": "Asher",
    "department": "Computer Science",
    "year": 3,
    "cgpa": 9.2,
    "subjects": {
        "Python": 95,
        "Java": 92,
        "DBMS": 88
    }
}


# 4. Create the prompt template
student_prompt = ChatPromptTemplate.from_template(
    """
    You are an academic performance analyst.

    Analyse the following student information:

    {student_data}

    Provide:

    1. A brief academic performance summary.
    2. Subject-wise performance analysis.
    3. Strengths of the student.
    4. Areas that need improvement.
    5. Overall recommendations.

    Keep the response professional and easy to understand.
    """
)


# 5. Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)


# 6. Compose the prompt and model into a chain
student_chain = student_prompt | model


# 7. Convert student data into JSON and invoke the chain
response = student_chain.invoke({
    "student_data": json.dumps(student_data, indent=4)
})


# 8. Display the generated response
print("\n========== Student Performance Report ==========\n")
print(response.content)
