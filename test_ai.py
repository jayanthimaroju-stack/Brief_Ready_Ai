from ai_engine import analyze_project
import json

project = """
I want to build an online food delivery application.
Users can browse restaurants and order food.
"""

try:

    print("Connecting to Groq AI...")

    result = analyze_project(project)

    print("\nAI ANALYSIS SUCCESSFUL!\n")

    print(json.dumps(result, indent=4))

except Exception as e:

    print("Error:", e)