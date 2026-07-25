# EduMentor-AI

EduMentor-AI is a Streamlit-based learning assistant that helps students upload notes, generate summaries, create quizzes, and manage study plans.

## Features

- Secure signup and login with local SQLite authentication
- Theme support: Light and Dark modes
- Sidebar navigation for:
  - Dashboard
  - Upload Notes
  - Summary
  - Quiz
  - Study Planner
  - AI Mentor
  - Analytics
  - Profile / Logout
- PDF note upload and preview
- AI-powered summary generation
- Quiz generation from uploaded notes
- Study planner generation based on exam date and subject inputs
- Learning analytics with charts and metrics

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the app:

```bash
streamlit run app.py
```

## Authentication Flow

- `Signup` creates a new user account and logs the user in automatically.
- `Login` authenticates an existing user and preserves their session.
- `Profile` shows the authenticated user name and email.
- `Logout` clears the session and returns to the login/signup options.

## Usage

1. Choose a theme in the sidebar.
2. Signup or login to enable authenticated pages.
3. Use `Upload Notes` to upload a PDF study note.
4. Generate summaries in `Summary`.
5. Create quizzes in `Quiz`.
6. Build a study schedule in `Study Planner`.
7. Ask questions in `AI Mentor` once notes are uploaded.
8. View progress metrics in `Analytics`.

## Notes

- The SQLite database file is stored at `database/edumentor.db`.
- The app uses local authentication logic in `database/models.py`.
- `styles/light.css` and `styles/dark.css` provide theme styling.
