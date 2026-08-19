import streamlit as st

def unit_converter():

    st.header("📏 Unit Converter")

    category = st.selectbox(
        "Choose Conversion Type",
        ["Length", "Weight", "Temperature"]
    )

    value = st.number_input("Enter Value", value=0.0)

    if category == "Length":

        conversion = st.selectbox(
            "Convert",
            [
                "Meter ➜ Kilometer",
                "Kilometer ➜ Meter"
            ]
        )

        if st.button("Convert"):

            if conversion == "Meter ➜ Kilometer":
                result = value / 1000

            else:
                result = value * 1000

            st.success(f"Result = {result}")

    elif category == "Weight":

        conversion = st.selectbox(
            "Convert",
            [
                "Gram ➜ Kilogram",
                "Kilogram ➜ Gram"
            ]
        )

        if st.button("Convert"):

            if conversion == "Gram ➜ Kilogram":
                result = value / 1000

            else:
                result = value * 1000

            st.success(f"Result = {result}")

    elif category == "Temperature":

        conversion = st.selectbox(
            "Convert",
            [
                "Celsius ➜ Fahrenheit",
                "Fahrenheit ➜ Celsius"
            ]
        )

        if st.button("Convert"):

            if conversion == "Celsius ➜ Fahrenheit":
                result = (value * 9/5) + 32

            else:
                result = (value - 32) * 5/9

            st.success(f"Result = {result:.2f}")