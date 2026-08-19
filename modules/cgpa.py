import streamlit as st

def cgpa_calculator():

    st.header("🎓 CGPA Calculator")

    subjects = st.number_input(
        "Number of Subjects",
        min_value=1,
        max_value=10,
        value=5
    )

    grade_points = {
        "A+": 10,
        "A": 9,
        "B+": 8,
        "B": 7,
        "C+": 6,
        "C": 5,
        "D": 4,
        "F": 0
    }

    total = 0

    for i in range(subjects):

        grade = st.selectbox(
            f"Grade of Subject {i + 1}",
            list(grade_points.keys())
        )

        total += grade_points[grade]

    if st.button("Calculate CGPA"):
        cgpa = total / subjects
        st.success(f"Your CGPA = {cgpa:.2f}")