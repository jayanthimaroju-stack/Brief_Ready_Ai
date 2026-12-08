import os
import json

from groq import Groq
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = Groq(api_key=api_key)


def analyze_project(project_description):

    system_prompt = """
    You are BriefReady AI, an expert software project
    requirement analyst.

    Your job is to transform vague project ideas into
    clear and structured project requirements.

    Analyze the user's project description carefully.

    Return the following:

    1. Confirmed Requirements:
       Identify requirements explicitly mentioned by the user.

    2. Missing Requirements:
       Identify important information that is not specified.

    3. Client Questions:
       Generate useful questions that a developer should
       ask the client before development.

    4. Structured Project Brief:
       Create a clear project brief containing:
       - Project Overview
       - Main Objectives
       - Functional Requirements
       - Non-Functional Requirements
       - Scope of the Project

    IMPORTANT RULES:

    - Never invent confirmed requirements.
    - Do not treat assumptions as confirmed facts.
    - Clearly identify unspecified information.
    - Avoid repeating the same information.
    - Generate relevant and practical questions.
    - Keep the output clear and professional.

    Return ONLY valid JSON using this exact structure:

    {
        "confirmed_requirements": [],
        "missing_requirements": [],
        "client_questions": [],
        "project_brief": ""
    }
    """

    try:

        completion = client.chat.completions.create(

            model="openai/gpt-oss-120b",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": project_description
                }
            ],

            response_format={"type": "json_object"},

            temperature=0.2,

            max_completion_tokens=3000
        )

        # Extract AI response
        ai_response = completion.choices[0].message.content

        # Convert JSON string into Python dictionary
        result = json.loads(ai_response)

        # Validate required fields
        required_fields = [
            "confirmed_requirements",
            "missing_requirements",
            "client_questions",
            "project_brief"
        ]

        for field in required_fields:
            if field not in result:
                raise ValueError(f"Missing AI response field: {field}")

        return result

    except Exception as e:

        print("AI Engine Error:", str(e))

        raise RuntimeError("AI analysis failed. Please try again.")