import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_plan(subjects, exam_date, hours, user_name="", preference=""):

    prompt = f"""
You are an expert Study Planner.

Create a day-wise study plan for {user_name or 'the student'}.
Learning preference: {preference or 'Balanced'}.

Exam Date:
{exam_date}

Daily Study Hours:
{hours}

Subjects:
{subjects}

Return:

Daily Schedule

Revision Plan

Important Tips

Motivation
"""

    response = model.generate_content(prompt)

    return response.text