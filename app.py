import streamlit as st

# ---------------- IMPORT VIEWS --------------- #

from views.dashboard import show_dashboard
from views.upload_notes import show_upload
from views.summary import show_summary
from views.quiz import show_quiz
from views.planner import show_planner
from views.chatbot import show_chat
from views.analytics import show_analytics
from views.landing import show_landing
from views.login import show_login
from views.signup import show_signup
from views.profile import show_profile

from database.models import create_user, authenticate_user

# ---------------- IMPORT COMPONENTS ---------------- #

from components.navbar import navbar
from components.sidebar import show_sidebar

# ---------------- DATABASE ---------------- #

from database.models import create_tables

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="EduMentor AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ---------------- #

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

# ---------------- LOAD CSS ---------------- #

def load_css():
    stylesheet = "styles/dark.css" if st.session_state.theme == "dark" else "styles/light.css"
    with open(stylesheet, "r", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ---------------- CREATE DATABASE ---------------- #

create_tables()

# ---------------- SESSION STATE ---------------- #

if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "user_email" not in st.session_state:
    st.session_state.user_email = ""

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "user_preference" not in st.session_state:
    st.session_state.user_preference = ""

# ---------------- NAVBAR ---------------- #

navbar()

# ---------------- SIDEBAR ---------------- #

selected = show_sidebar()

# ---------------- ROUTER ---------------- #

if selected == "Dashboard":
    if st.session_state.authenticated:
        show_dashboard()
    else:
        st.warning("Please login to access the dashboard.")

elif selected == "Landing":
    show_landing()

elif selected == "Upload Notes":
    show_upload()

elif selected == "Summary":
    show_summary()

elif selected == "Quiz":
    show_quiz()

elif selected == "Study Planner":
    show_planner()

elif selected == "AI Mentor":
    show_chat()

elif selected == "Analytics":
    show_analytics()

elif selected == "Profile":
    if st.session_state.authenticated:
        show_profile()
    else:
        st.info("Login or Signup to view profile details and saved progress.")

elif selected == "Logout":
    st.session_state.authenticated = False
    st.session_state.user_email = ""
    st.session_state.user_name = ""
    st.success("You have been logged out.")

elif selected == "Login":
    login, email, password = show_login()
    if login:
        if not email.strip() or not password:
            st.warning("Enter both email and password.")
        else:
            user_auth = authenticate_user(email.strip(), password)
            if user_auth:
                user_name, user_preference = user_auth
                st.session_state.authenticated = True
                st.session_state.user_email = email.strip()
                st.session_state.user_name = user_name
                st.session_state.user_preference = user_preference or ""
                st.success(f"Welcome back, {user_name}!")
            else:
                st.error("Invalid login details. Please try again.")

elif selected == "Signup":
    signup, name, email, password, preference = show_signup()
    if signup:
        if not name.strip() or not email.strip() or not password:
            st.warning("Fill in all fields to create your account.")
        else:
            created = create_user(name.strip(), email.strip(), password, preference)
            if created:
                st.session_state.authenticated = True
                st.session_state.user_name = name.strip()
                st.session_state.user_email = email.strip()
                st.session_state.user_preference = preference
                st.success("Account created successfully! You are now logged in.")
            else:
                st.error("This email is already registered. Please log in instead.")
