import streamlit as st
from streamlit_option_menu import option_menu


def show_sidebar():

    with st.sidebar:

        st.markdown(
            """
            <div class="sidebar-brand">
                <div>
                    <h2>EduMentor AI</h2>
                    <p>Premium AI learning dashboard</p>
                </div>
                <span class="status-badge">PRO</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("<div class='sidebar-user'>👋 Hello, {}</div>".format(st.session_state.user_name or "Scholar"), unsafe_allow_html=True)

        theme_choice = st.radio(
            "",
            ["Dark", "Light"],
            index=0 if st.session_state.theme == "dark" else 1,
            horizontal=True,
        )
        st.session_state.theme = theme_choice.lower()

        st.markdown("<hr class='sidebar-divider'>", unsafe_allow_html=True)

        options = [
            "Landing",
            "Dashboard",
            "Upload Notes",
            "Summary",
            "Quiz",
            "Study Planner",
            "AI Mentor",
            "Analytics",
            "Profile",
        ]

        if not st.session_state.authenticated:
            options.extend(["Login", "Signup"])
        else:
            options.append("Logout")

        selected = option_menu(
            menu_title="",
            options=options,
            icons=[
                "house-fill",
                "cloud-upload-fill",
                "file-earmark-text-fill",
                "patch-question-fill",
                "calendar2-check-fill",
                "robot",
                "bar-chart-fill",
                "person-circle",
                "box-arrow-in-right" if not st.session_state.authenticated else "box-arrow-right",
                "person-plus" if not st.session_state.authenticated else ""
            ][: len(options)],
            default_index=0,
            styles={
                "container": {
                    "padding": "14px",
                    "background-color": "rgba(30, 41, 59, 0.95)",
                    "border-radius": "24px"
                },
                "icon": {
                    "color": "#F8FAFC",
                    "font-size": "18px"
                },
                "nav-link": {
                    "font-size": "16px",
                    "text-align": "left",
                    "margin": "6px",
                    "padding": "14px",
                    "border-radius": "14px",
                    "color": "#CBD5E1",
                    "--hover-color": "rgba(124, 58, 237, 0.16)",
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg,#7C3AED,#EC4899)",
                    "color": "#F8FAFC",
                }
            }
        )

    return selected