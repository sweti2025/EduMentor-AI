import streamlit as st
import tempfile
import fitz  # PyMuPDF
from ai.summarizer import summarize
from ai.quiz_generator import generate_quiz


def extract_text(file_bytes):

    text = ""
    document = fitz.open(stream=file_bytes, filetype="pdf")

    for page in document:
        text += page.get_text()

    return text


def save_pdf(file_bytes):

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    temp_file.write(file_bytes)
    temp_file.close()
    return temp_file.name


def show_upload():

    st.title("📄 Upload Notes")

    uploaded_file = st.file_uploader(
        "Upload your Study Notes (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        file_bytes = uploaded_file.read()
        st.session_state.pdf_text = extract_text(file_bytes)
        st.session_state.pdf_path = save_pdf(file_bytes)

        st.success("✅ PDF Uploaded Successfully")

        st.write("### Preview")

        st.text_area(
            "",
            st.session_state.pdf_text[:2500],
            height=300
        )

        st.info(
            f"Characters Extracted : {len(st.session_state.pdf_text)}"
        )

        st.markdown("### Quick Automation")

        if st.button("Auto Generate Summary"):
            if st.session_state.pdf_path:
                with st.spinner("Generating your personalized summary..."):
                    summary_text = summarize(
                        st.session_state.pdf_path,
                        st.session_state.user_name,
                        st.session_state.user_preference,
                    )
                st.markdown(
                    f"<div class='dashboard-panel'><pre style='white-space:pre-wrap;margin:0;'>{summary_text}</pre></div>",
                    unsafe_allow_html=True,
                )

        if st.button("Auto Create Quiz"):
            if st.session_state.pdf_text:
                with st.spinner("Creating personalized quiz..."):
                    quiz_text = generate_quiz(
                        st.session_state.pdf_text,
                        st.session_state.user_name,
                        st.session_state.user_preference,
                    )
                st.markdown(
                    f"<div class='dashboard-panel'><pre style='white-space:pre-wrap;margin:0;'>{quiz_text}</pre></div>",
                    unsafe_allow_html=True,
                )
