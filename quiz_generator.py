import json
import re
from rag_pipeline import generate_ai_response


def generate_quiz(text: str, num_questions: int = 5) -> list[dict]:
    """Generate multiple-choice quiz questions from the supplied text using AI."""
    if not text or not text.strip():
        return []

    # Bahut lambe text ko trim karein taaki prompt fast aur accurate rahe
    clean_text = text.strip()[:8000]

    prompt = f"""
Create {num_questions} clear multiple-choice questions based strictly on the study material below.

Rules:
1. Every question must be a complete, meaningful question based on the actual content.
2. Provide exactly 4 distinct, realistic options for each question (do NOT use placeholders like "Option A").
3. Set "answer" to the EXACT string of the correct option from "options".
4. Return ONLY a valid JSON array. Do not wrap in markdown code blocks or extra text.

Format:
[
  {{
    "question": "Full question text here?",
    "options": ["Choice 1", "Choice 2", "Choice 3", "Choice 4"],
    "answer": "Choice 1"
  }}
]

Study Material:
{clean_text}
"""

    raw_response = generate_ai_response(prompt)

    if not raw_response:
        return []

    # Agar response ```json ... ``` ke andar aaye toh clean karein
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_response.strip(), flags=re.IGNORECASE)

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        # JSON array nikalne ki koshish agar extra text ho
        match = re.search(r"\[.*\]", cleaned, flags=re.DOTALL)
        if not match:
            return []
        try:
            data = json.loads(match.group(0))
        except json.JSONDecodeError:
            return []

    if not isinstance(data, list):
        return []

    valid_questions = []
    for item in data[:num_questions]:
        if not isinstance(item, dict):
            continue
        question = str(item.get("question", "")).strip()
        options = item.get("options", [])
        answer = str(item.get("answer", "")).strip()

        if (
            question
            and isinstance(options, list)
            and len(options) == 4
            and answer
        ):
            clean_options = [str(opt).strip() for opt in options if str(opt).strip()]
            if answer not in clean_options:
                clean_options[0] = answer
            valid_questions.append({
                "question": question,
                "options": clean_options,
                "answer": answer,
            })

    return valid_questions