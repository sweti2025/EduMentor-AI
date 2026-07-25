import streamlit as st


def show_login():

    st.markdown(
        """
        <div class="auth-layout">
            <div class="auth-hero">
                <h1>Welcome Back</h1>
                <p>Sign in to your AI-powered learning hub and continue building high-impact study habits.</p>
                <div class="auth-pill">Premium Notes</div>
                <div class="auth-pill">Adaptive Planner</div>
                <div class="auth-pill">Instant Mentor</div>
            </div>
            <div class="auth-card">
                <h2>Login to EduMentor AI</h2>
                <p>Secure access to your personalized study dashboard.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    email = st.text_input(
        "Email",
        placeholder="name@college.edu",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter your password",
        key="login_password"
    )

    st.markdown("<div class='auth-aux'><a href='#'>Forgot Password?</a> | <a href='#'>Google Sign-In (Coming Soon)</a></div>", unsafe_allow_html=True)

    login = st.button("Login")

    return login, email, password