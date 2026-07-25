import streamlit as st
from components.cards import info_card


def show_dashboard():

    user_name = st.session_state.user_name or "Scholar"
    preference = st.session_state.user_preference or "your learning preference"

    st.markdown(
        f"""
        <div class="dashboard-hero">
            <div class="dashboard-hero-copy">
                <p class="eyebrow">AI Study Companion</p>
                <h1>Welcome back, {user_name}.</h1>
                <p>Ready with personalized support for {preference}.</p>
            </div>
            <div class="hero-summary">
                <div class="hero-pill">Next session in <strong>2h 15m</strong></div>
                <div class="hero-pill">Study streak: <strong>15 days</strong></div>
                <div class="hero-pill">Notes ready: <strong>1</strong></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        info_card("Study Streak", "15 Days", "🔥", "Keep your learning momentum.")

    with c2:
        info_card("Uploaded Notes", "28", "📄", "Ready for deep review.")

    with c3:
        info_card("Quiz Sessions", "12", "🧠", "Practice with AI-powered questions.")

    with c4:
        info_card("Mentor Score", "91%", "🎯", "Accuracy of personalized guidance.")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="dashboard-band">
            <div class="band-card band-glow-blue">
                <h3>Focused Revision</h3>
                <p>Use your uploaded notes to build a powerful review routine.</p>
            </div>
            <div class="band-card band-glow-violet">
                <h3>Quiz Momentum</h3>
                <p>Strengthen weak topics with AI-generated practice questions.</p>
            </div>
            <div class="band-card band-glow-pink">
                <h3>Planner Update</h3>
                <p>Daily study recommendations adapt to your exam date.</p>
            </div>
        </div>

        <div class="dashboard-band">
            <div class="band-card band-glow-blue">
                <h3>AI Tip of the Day</h3>
                <p>Review top concepts in short bursts to improve memory retention.</p>
            </div>
            <div class="band-card band-glow-violet">
                <h3>Recommended Next Action</h3>
                <p>Attempt the DBMS quiz and revise SQL today for stronger mastery.</p>
            </div>
            <div class="band-card band-glow-pink">
                <h3>Learning Streak</h3>
                <p>Keep the streak going with daily notes uploads and planner updates.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("### 📈 Weekly Learning Pulse")
        st.line_chart({"Session Minutes": [24, 32, 45, 52, 61, 70, 74]})

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("### 🔍 Study Focus")
        st.markdown(
            """
            <div class="dashboard-panel">
                <ul class="dashboard-list">
                    <li>Review AI summaries daily</li>
                    <li>Practice quiz questions from uploaded notes</li>
                    <li>Set timed revision sessions</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown("### 🧾 Quick Actions")
        st.markdown(
            """
            <div class="status-panel">
                <div><strong>Upload Notes</strong> to refresh AI summaries.</div>
                <div><strong>Generate Quiz</strong> to test your recall.</div>
                <div><strong>Build Planner</strong> to organize the week.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### ⚡ AI Toolkit")
    st.markdown(
        """
        <div class="dashboard-band">
            <div class="band-card band-glow-blue">
                <h3>Smart Notes</h3>
                <p>Generate instant summaries and highlight key concepts.</p>
            </div>
            <div class="band-card band-glow-violet">
                <h3>Practice Ready</h3>
                <p>Build quick quizzes from lecture notes anytime.</p>
            </div>
            <div class="band-card band-glow-pink">
                <h3>Focus Planner</h3>
                <p>Set up your study schedule with AI recommendations.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
