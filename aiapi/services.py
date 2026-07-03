import os
from google import genai
from google.genai import types
from .schemas import Quiz
from dotenv import load_dotenv

load_dotenv()

class ApiServices:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        print("API Key:", api_key)   # Temporary for debugging
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"

    def textQuery(self, prompt: str) -> str:
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )
            return response.text
        except Exception as e:
            return f"Error: {e}"

    def generate_quiz(self, topic: str, num_questions: int, difficulty: int):
        prompt = (
            f"Generate a {num_questions}-question multiple choice quiz about '{topic}'. "
            f"The difficulty level should be {difficulty} out of 10. "
            "Ensure the questions are accurate and the correct answer is always included in the options."
        )

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=Quiz,
                    temperature=0.7,
                ),
            )
            print("RAW TEXT:", response.text)
            print("PARSED:", response.parsed)
            return response.parsed
        except Exception as e:
            print("EXCEPTION IN generate_quiz:", e)
            return {"error": f"Error generating quiz: {e}"}
