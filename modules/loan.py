import streamlit as st

def loan_calculator():

    st.header("🏦 Loan Calculator")

    loan_amount = st.number_input(
        "Loan Amount (₹)",
        min_value=0.0,
        value=500000.0
    )

    interest_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=8.5
    )

    years = st.number_input(
        "Loan Period (Years)",
        min_value=1,
        value=10
    )

    if st.button("Calculate Loan"):

        monthly_rate = interest_rate / 12 / 100
        months = years * 12

        if monthly_rate == 0:
            emi = loan_amount / months
        else:
            emi = (
                loan_amount
                * monthly_rate
                * (1 + monthly_rate) ** months
                / ((1 + monthly_rate) ** months - 1)
            )

        total_payment = emi * months
        total_interest = total_payment - loan_amount

        st.success(f"💰 Monthly EMI = ₹{emi:,.2f}")
        st.info(f"💵 Total Payment = ₹{total_payment:,.2f}")
        st.warning(f"📈 Total Interest = ₹{total_interest:,.2f}")