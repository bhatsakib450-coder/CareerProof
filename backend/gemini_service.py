
import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from groq import Groq

# Load environment variables
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Gemini
gemini_client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY else None
)

# Backward compatibility
client = gemini_client

# Initialize Groq
groq_client = (
    Groq(api_key=GROQ_API_KEY)
    if GROQ_API_KEY else None
)


def analyze_resume_with_ai(resume_text: str):

    prompt = f"""
You are a professional career advisor.

Analyze this resume for ALL career fields:
IT, Medical, Healthcare, Business, Finance,
Education, Engineering, Design, Government
and other professional fields.

Do not assume everyone belongs to IT.
Do not invent qualifications or experience.
Give realistic recommendations based only on the resume.

Return ONLY a valid JSON object with exactly these fields:

{{
    "resume_score": 0,
    "career_field": "",
    "strengths": [],
    "weaknesses": [],
    "missing_skills": [],
    "suitable_career_roles": [],
    "improvement_roadmap": []
}}

Resume:
{resume_text}
"""

    errors = []

    # Try Gemini first
    if gemini_client:
        for attempt in range(2):
            try:
                response = gemini_client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json"
                    )
                )

                result = json.loads(response.text)
                result["ai_provider"] = "Gemini"
                return result

            except Exception as e:
                errors.append(f"Gemini: {str(e)}")

                error_message = str(e).upper()

                if "503" in error_message or "UNAVAILABLE" in error_message:
                    if attempt == 0:
                        time.sleep(3)
                        continue

                break
    else:
        errors.append("Gemini API key is not configured.")

    # Use Groq if Gemini fails
    if groq_client:
        try:
            response = groq_client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                temperature=0.2
            )

            result = json.loads(
                response.choices[0].message.content
            )

            result["ai_provider"] = "Groq"
            return result

        except Exception as e:
            errors.append(f"Groq: {str(e)}")
    else:
        errors.append("Groq API key is not configured.")

    raise ValueError(
        "All AI providers failed. Details: " + " | ".join(errors)
    )
