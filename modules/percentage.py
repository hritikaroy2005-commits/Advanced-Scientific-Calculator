import streamlit as st

def percentage_calculator():

    st.header("📊 Percentage Calculator")

    option = st.selectbox(
        "Choose Calculation",
        [
            "Percentage of a Number",
            "Percentage Increase",
            "Percentage Decrease"
        ]
    )

    if option == "Percentage of a Number":

        number = st.number_input("Enter Number", value=100.0)
        percentage = st.number_input("Enter Percentage (%)", value=10.0)

        if st.button("Calculate Percentage"):

            result = number * percentage / 100

            st.success(f"Result = {result:.2f}")

    elif option == "Percentage Increase":

        original = st.number_input("Original Value", value=100.0)
        new = st.number_input("New Value", value=120.0)

        if st.button("Calculate Increase"):

            result = ((new - original) / original) * 100

            st.success(f"Percentage Increase = {result:.2f}%")

    else:

        original = st.number_input("Original Value", value=100.0)
        new = st.number_input("New Value", value=80.0)

        if st.button("Calculate Decrease"):

            result = ((original - new) / original) * 100

            st.success(f"Percentage Decrease = {result:.2f}%")