import streamlit as st

def emi_calculator():

    st.header("💰 EMI Calculator")

    loan = st.number_input("Loan Amount (₹)", value=100000)

    rate = st.number_input("Annual Interest Rate (%)", value=8.5)

    years = st.number_input("Loan Tenure (Years)", value=5)

    if st.button("Calculate EMI"):

        monthly_rate = rate / (12 * 100)
        months = years * 12

        emi = (loan * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)

        st.success(f"Monthly EMI = ₹ {emi:.2f}")
        st.info(f"Total Payment = ₹ {emi * months:.2f}")
        st.warning(f"Total Interest = ₹ {(emi * months) - loan:.2f}")