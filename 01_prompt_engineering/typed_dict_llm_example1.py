
import json
from typing import TypedDict

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


# 1. Load environment variables
load_dotenv()


# 2. Define the structure of the subjects dictionary
class Subjects(TypedDict):
    Python: int
    Java: int
    DBMS: int


# 3. Define the structure of the student dictionary
class Student(TypedDict):
    name: str
    department: str
    year: int
    cgpa: float
    subjects: Subjects


# 4. Create student data using the Student TypedDict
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


# 5. Create the prompt template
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


# 6. Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)


# 7. Compose the prompt and model
student_chain = student_prompt | model


# 8. Convert the dictionary into formatted JSON
student_json = json.dumps(student_data, indent=4)


# 9. Invoke the chain
response = student_chain.invoke({
    "student_data": student_json
})


# 10. Display the response
print("\n========== Student Performance Report ==========\n")
print(response.content)
