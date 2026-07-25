import streamlit as st
from ai.chat import ask_ai


def show_chat():
    st.markdown(
        """
        <div class="page-panel">
            <div class="panel-heading">
                <div class="panel-icon">🤖</div>
                <div>
                    <h1>AI Mentor</h1>
                    <p>Ask questions from your notes and get clear answers instantly.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "pdf_text" not in st.session_state:
        st.session_state.pdf_text = ""

    if st.session_state.pdf_text == "":
        st.warning("Please upload notes first.")
        return

    question = st.text_input("Ask anything from your notes...")

    if st.button("Ask AI"):
        if question.strip() == "":
            st.warning("Please enter a question.")
            return

        with st.spinner("Thinking..."):
            answer = ask_ai(
                st.session_state.pdf_text,
                question,
                st.session_state.user_name,
                st.session_state.user_preference,
            )

        st.markdown("### 💡 Answer")
        st.markdown(
            f"<div class='dashboard-panel'><p style='margin:0;'>{answer}</p></div>",
            unsafe_allow_html=True,
        )
