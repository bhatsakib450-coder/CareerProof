
import json
import time

from gemini_service import client
from google.genai import types


def generate_exam_questions(
    exam_name: str,
    subject: str,
    topics: list,
    question_count: int = 10,
    difficulty: str = "mixed"
):
    if client is None:
        raise ValueError("Gemini API key is not configured.")

    topic_text = ", ".join(topics)

    prompt = f"""
You are an expert Indian competitive examination question setter.

Create exactly {question_count} original multiple-choice questions.

Exam: {exam_name}
Subject: {subject}
Topics: {topic_text}
Difficulty: {difficulty}

Rules:
1. Generate original exam-style questions.
2. Each question must have exactly four options.
3. Only one option must be correct.
4. Include a clear explanation.
5. Questions must match the selected topics.
6. Avoid repeated questions.
7. Return valid JSON only.

Required JSON structure:

{{
  "exam_name": "{exam_name}",
  "subject": "{subject}",
  "questions": [
    {{
      "question": "Question text",
      "options": {{
        "A": "Option A",
        "B": "Option B",
        "C": "Option C",
        "D": "Option D"
      }},
      "correct_answer": "A",
      "explanation": "Explanation",
      "topic": "Topic name",
      "difficulty": "Easy"
    }}
  ]
}}
"""

    response = None

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            break

        except Exception as error:
            error_message = str(error).lower()

            temporary_error = (
                "503" in error_message
                or "unavailable" in error_message
                or "high demand" in error_message
            )

            if temporary_error and attempt < 2:
                wait_seconds = 5 * (attempt + 1)
                print(
                    f"Gemini is busy. Retrying in {wait_seconds} seconds..."
                )
                time.sleep(wait_seconds)
                continue

            raise ValueError(
                f"Gemini question generation failed: {str(error)}"
            ) from error

    if response is None or not response.text:
        raise ValueError("Gemini did not return any questions.")

    try:
        result = json.loads(response.text)
    except Exception as error:
        raise ValueError("Gemini returned invalid JSON.") from error

    questions = result.get("questions", [])

    if len(questions) != question_count:
        raise ValueError(
            f"Expected {question_count} questions, "
            f"but received {len(questions)}."
        )

    for question in questions:
        required_fields = [
            "question",
            "options",
            "correct_answer",
            "explanation",
            "topic",
            "difficulty"
        ]

        if not all(key in question for key in required_fields):
            raise ValueError("A generated question is incomplete.")

        if not isinstance(question["options"], dict):
            raise ValueError("Question options must be a JSON object.")

        if set(question["options"].keys()) != {"A", "B", "C", "D"}:
            raise ValueError("Each question must have exactly four options.")

        if question["correct_answer"] not in {"A", "B", "C", "D"}:
            raise ValueError("Invalid correct answer.")

    return result
