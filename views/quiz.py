import streamlit as st
from ai.quiz_generator import generate_quiz


def show_quiz():

    st.markdown(
        """
        <div class="page-panel">
            <div class="panel-heading">
                <div class="panel-icon">🧠</div>
                <div>
                    <h1>AI Quiz</h1>
                    <p>Generate practice questions from your uploaded notes and test your recall.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.pdf_text == "":
        st.warning("Please upload notes first.")
        return

    if st.button("Generate Quiz"):
        with st.spinner("Creating Questions..."):
            quiz = generate_quiz(
                st.session_state.pdf_text,
                st.session_state.user_name,
                st.session_state.user_preference,
            )
        st.markdown(
            f"<div class='dashboard-panel'><pre style='white-space:pre-wrap;margin:0;'>{quiz}</pre></div>",
            unsafe_allow_html=True,
        )
