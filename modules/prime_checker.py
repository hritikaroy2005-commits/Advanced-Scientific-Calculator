import streamlit as st

def prime_checker():

    st.header("🔢 Prime Number & Factor Checker")

    number = st.number_input(
        "Enter a Number",
        min_value=1,
        value=10,
        step=1
    )

    if st.button("Check Number"):

        factors = []

        for i in range(1, number + 1):
            if number % i == 0:
                factors.append(i)

        if len(factors) == 2:
            st.success(f"✅ {number} is a Prime Number")
        else:
            st.info(f"❌ {number} is not a Prime Number")

        st.write(f"**Factors:** {factors}")