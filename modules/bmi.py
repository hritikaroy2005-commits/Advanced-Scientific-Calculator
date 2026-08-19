import streamlit as st

def bmi_calculator():

    st.header("🩺 BMI Calculator")

    weight = st.number_input("Weight (kg)", value=45.0)

    height = st.number_input("Height", value=167.0)

    height_unit = st.selectbox(
        "Height Unit",
        ["cm", "m", "feet"]
    )

    if st.button("Calculate BMI"):

        if height_unit == "cm":
            height = height / 100

        elif height_unit == "feet":
            height = height * 0.3048

        # agar meter hai to kuch nahi karna

        bmi = weight / (height ** 2)

        st.success(f"Your BMI = {bmi:.2f}")

        if bmi < 18.5:
            st.info("Category: Underweight")
        elif bmi < 25:
            st.success("Category: Normal Weight")
        elif bmi < 30:
            st.warning("Category: Overweight")
        else:
            st.error("Category: Obese")