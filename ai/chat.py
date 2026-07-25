import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_ai(notes, question, user_name="", preference=""):

    prompt = f"""
You are EduMentor AI.

Personalize the answer for {user_name or 'the student'}.
Learning preference: {preference or 'Balanced'}.

Answer ONLY from these study notes.
If the answer is not available in the notes, reply:
"I couldn't find this information in your uploaded notes."

Notes:

{notes}

Question:

{question}
"""

    response = model.generate_content(prompt)

    return response.text