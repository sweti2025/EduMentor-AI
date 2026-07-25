import streamlit as st


def show_signup():

    st.markdown(
        """
        <div class="auth-layout">
            <div class="auth-hero">
                <h1>Create your account</h1>
                <p>Join EduMentor AI and start using premium AI study automation for notes, quizzes, planners, and analytics.</p>
                <div class="auth-pill">Tailored AI</div>
                <div class="auth-pill">College-ready</div>
                <div class="auth-pill">Professional UX</div>
            </div>
            <div class="auth-card">
                <h2>Sign up</h2>
                <p>Enter your details to launch your AI learning dashboard.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    name = st.text_input(
        "Full Name",
        key="signup_name"
    )

    email = st.text_input(
        "Email",
        key="signup_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="signup_password"
    )

    preference = st.selectbox(
        "Learning Style",
        [
            "Concise and quick",
            "Detailed explanations",
            "Visual examples",
            "Practice-focused",
            "Motivational guidance"
        ],
        index=0,
        key="signup_preference"
    )

    signup = st.button("Create Account")

    return signup, name, email, password, preference