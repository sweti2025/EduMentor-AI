import streamlit as st


def feature(icon, title, desc):

    st.markdown(
        f"""
        <div class="feature-card">
            <h2>{icon}</h2>
            <h3>{title}</h3>
            <p>{desc}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_landing():

    st.markdown(
        """
        <div class="hero">
            <div class="hero-copy">
                <p class="eyebrow">EduMentor AI</p>
                <h1>Modern AI learning designed for ambitious students.</h1>
                <p>Smart personalized study guidance, powered notes analysis, quiz generation, and AI mentoring — wrapped in a premium SaaS dashboard.</p>
                <a href="#" class="hero-cta">Start Learning with AI</a>
                <div class="stat-row">
                    <div class="stat-pill"><strong>98%</strong> faster note review</div>
                    <div class="stat-pill"><strong>24/7</strong> AI mentor access</div>
                    <div class="stat-pill"><strong>5x</strong> study efficiency uplift</div>
                    <div class="stat-pill"><strong>Pro</strong> SaaS experience</div>
                </div>
            </div>
            <div>
                <div class="auth-card">
                    <h2>Welcome to EduMentor AI</h2>
                    <p>Your premium AI study assistant for notes, quizzes, planners, and analytics.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        feature(
            "📄",
            "AI Notes Analyzer",
            "Upload PDFs and instantly get summaries, key points, and questions."
        )

    with c2:
        feature(
            "🧠",
            "Smart Quiz Generator",
            "Create MCQs, short answer, and practice questions from notes."
        )

    with c3:
        feature(
            "📅",
            "Study Planner",
            "Build a personalized timetable that adapts to your exam date."
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="dashboard-band">
            <div class="band-card band-glow-blue">
                <h3>AI Mentor Chatbot</h3>
                <p>Ask questions directly from notes for instant clarity.</p>
            </div>
            <div class="band-card band-glow-violet">
                <h3>Progress Analytics</h3>
                <p>Track streaks, accuracy, weak topics, and next actions.</p>
            </div>
            <div class="band-card band-glow-pink">
                <h3>Smart Recommendations</h3>
                <p>Receive targeted task suggestions based on your performance.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="testimonial-card">
            <p>“EduMentor AI transformed my college notes into a professional study workflow. It feels like a SaaS product built for top performers.”</p>
            <div class="testimonial-author">— Ayesha R., Computer Science</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
