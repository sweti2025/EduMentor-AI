import streamlit as st


def show_profile():
    st.markdown(
        """
        <div class="page-panel">
            <div class="panel-heading">
                <div class="panel-icon">👤</div>
                <div>
                    <h1>Your Profile</h1>
                    <p>Manage your EduMentor AI account details and logout securely.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.authenticated:
        st.markdown(f"**Name:** {st.session_state.user_name}")
        st.markdown(f"**Email:** {st.session_state.user_email}")
        st.markdown(f"**Learning Preference:** {st.session_state.user_preference or 'Standard'}")
        st.markdown("---")
        st.info("Your personalized AI learning settings are ready.")
    else:
        st.warning("Please login or signup to view profile details.")
