import streamlit as st


def navbar():

    col1, col2, col3 = st.columns([4, 3, 1])

    with col1:
        st.markdown(
            """
            <div class="topbar-brand">
                <div class="topbar-logo">EduMentor AI</div>
                <div class="topbar-subtitle">Smart Personalized Learning</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="topbar-search">
                <input type='text' placeholder='Search courses, notes, or AI insights...' />
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="topbar-actions">
                <button class='icon-btn'>🔔</button>
                <button class='icon-btn'>👤</button>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<hr class='topbar-divider'>", unsafe_allow_html=True)