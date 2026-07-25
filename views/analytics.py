import streamlit as st
import pandas as pd


def show_analytics():

    st.markdown(
        """
        <div class="page-panel">
            <div class="panel-heading">
                <div class="panel-icon">📊</div>
                <div>
                    <h1>Learning Analytics</h1>
                    <p>Visualize your study performance, streaks, and note progress.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    df = pd.DataFrame({
        "Subject": [
            "Machine Learning",
            "DBMS",
            "Operating System",
            "Computer Network",
            "Python",
        ],
        "Progress": [90, 75, 60, 80, 95],
    })

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Overall Progress", "80%")
        st.metric("Study Streak", "15 Days")
    with col2:
        st.metric("Notes Ready", "28")
        st.metric("Quiz Accuracy", "91%")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="dashboard-band">
            <div class="band-card band-glow-blue">
                <h3>Weak Topics</h3>
                <p>Operating System and DBMS need follow-up practice this week.</p>
            </div>
            <div class="band-card band-glow-violet">
                <h3>Accuracy Trend</h3>
                <p>Your quiz accuracy is improving with AI-generated review content.</p>
            </div>
            <div class="band-card band-glow-pink">
                <h3>Action Plan</h3>
                <p>Focus on one high-impact topic each session to maximize retention.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.bar_chart(df.set_index("Subject"))
