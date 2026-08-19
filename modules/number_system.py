import streamlit as st

def number_system_converter():

    st.header("🔢 Number System Converter")

    number = st.text_input("Enter a number")

    conversion = st.selectbox(
        "Convert From",
        ["Decimal", "Binary", "Octal", "Hexadecimal"]
    )

    if st.button("Convert"):

        try:

            if conversion == "Decimal":
                value = int(number, 10)

            elif conversion == "Binary":
                value = int(number, 2)

            elif conversion == "Octal":
                value = int(number, 8)

            else:
                value = int(number, 16)

            st.success(f"Decimal: {value}")
            st.info(f"Binary: {bin(value)[2:]}")
            st.info(f"Octal: {oct(value)[2:]}")
            st.info(f"Hexadecimal: {hex(value)[2:].upper()}")

        except ValueError:

            st.error("❌ Invalid number for selected number system.")