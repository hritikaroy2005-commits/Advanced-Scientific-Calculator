import streamlit as st

def currency_converter():

    st.header("💱 Currency Converter")

    amount = st.number_input(
        "Enter Amount",
        min_value=0.0,
        value=100.0
    )

    from_currency = st.selectbox(
        "From Currency",
        ["INR", "USD", "EUR", "GBP"]
    )

    to_currency = st.selectbox(
        "To Currency",
        ["INR", "USD", "EUR", "GBP"]
    )

    rates = {
        "INR": 1,
        "USD": 90,
        "EUR": 105,
        "GBP": 120
    }

    if st.button("Convert"):

        amount_in_inr = amount * rates[from_currency]

        result = amount_in_inr / rates[to_currency]

        st.success(f"{amount} {from_currency} = {result:.2f} {to_currency}")