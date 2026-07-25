import streamlit as st
from ai.planner import generate_plan


def show_planner():

    st.title("📅 AI Study Planner")

    subjects = st.text_area(
        "Subjects (comma separated)",
        placeholder="ML, DBMS, OS, CN, Python"
    )

    exam_date = st.date_input("Exam Date")

    hours = st.slider(
        "Study Hours Per Day",
        1,
        12,
        4
    )

    if st.button("Generate Study Plan"):

        with st.spinner("Creating your study plan..."):

            plan = generate_plan(
                subjects,
                exam_date,
                hours,
                st.session_state.user_name,
                st.session_state.user_preference,
            )

        st.success("Study Plan Ready!")

        st.markdown(plan)