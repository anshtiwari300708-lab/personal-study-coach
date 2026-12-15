import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
import time
from google.genai.errors import ServerError
from vector_store import search_chunks


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=gemini_api_key)

def generate_ai_response(prompt: str, temperature: float = 0.2, retries: int = 3):
    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(temperature=temperature),
            )
            return response.text
        except ServerError:
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))





def ask_question(question, document_id):

    chunks = search_chunks(
        question,
        document_id
    )

    if not chunks:
        return "No relevant information found in the document."

    context = "\n\n".join(
        [
            f"Page {chunk['page']}: {chunk['text']}"
            for chunk in chunks
        ]
    )

    prompt = f"""
    You are a personal study coach.

    Answer the question using ONLY the
    provided study material.

    If the answer is not present in the
    material, clearly say so.

    STUDY MATERIAL:
    {context}

    STUDENT QUESTION:
    {question}

    Give a clear and simple explanation.
    Include examples wherever useful.
    """

    answer = generate_ai_response(prompt)

    sources = sorted(set(
        chunk["page"] for chunk in chunks
    ))

    return answer + "\n\nSource pages: " + ", ".join(
        map(str, sources)
    )


def summarize_document(document_id):

    chunks = search_chunks(
        "Give an overview of the main topics and concepts",
        document_id,
        top_k=8
    )

    if not chunks:
        return "No document content found."

    context = "\n\n".join(
        chunk["text"] for chunk in chunks
    )

    prompt = f"""
    Summarize the following study material.

    Include:
    1. Main topics
    2. Important concepts
    3. Key definitions
    4. Important points for exams

    MATERIAL:
    {context}
    """

    return generate_ai_response(prompt)
