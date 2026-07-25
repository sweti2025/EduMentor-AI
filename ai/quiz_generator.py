import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_quiz(notes, user_name="", preference=""):

    prompt = f"""
You are an AI Teacher.

Generate 10 MCQ questions tailored for {user_name or 'the student'}.
Learning preference: {preference or 'Balanced'}.

Format:

Question

A)

B)

C)

D)

Answer:

Notes:

{notes}
"""

    response = model.generate_content(prompt)

    return response.text