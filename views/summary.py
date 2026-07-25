import streamlit as st
from ai.summarizer import summarize


def show_summary():

    st.markdown(
        """
        <div class="page-panel">
            <div class="panel-heading">
                <div class="panel-icon">📄</div>
                <div>
                    <h1>AI Summary</h1>
                    <p>Transform your notes into concise, easy-to-review summaries.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.pdf_path is None:
        st.warning("Please upload notes first.")
        return

    if st.button("Generate Summary"):
        with st.spinner("Generating Summary..."):
            result = summarize(
                st.session_state.pdf_path,
                st.session_state.user_name,
                st.session_state.user_preference,
            )
        st.success("Done!")
        st.markdown(
            f"<div class='dashboard-panel'><pre style='white-space:pre-wrap;margin:0;'>{result}</pre></div>",
            unsafe_allow_html=True,
        )
