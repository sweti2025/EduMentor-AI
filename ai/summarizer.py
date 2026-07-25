import google.generativeai as genai
import fitz
import os
from dotenv import load_dotenv

load_dotenv()

def configure_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY environment variable. Please set a valid API key.")
    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash")

model = configure_model()


def extract_text(pdf_path):
    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    return text


def summarize(pdf_path, user_name="", preference=""):

    text = extract_text(pdf_path)

    prompt = f"""
    You are EduMentor AI.

    Personalize this summary for {user_name or 'the student'}.
    Learning preference: {preference or 'Balanced'}.

    Summarize the following notes.
    Make sections.
    Keep important formulas.
    Explain in simple English.

    Notes:

    {text}
    """

    response = model.generate_content(prompt)

    return response.text