import streamlit as st
from datetime import date

def age_calculator():

    st.header("🎂 Age Calculator")

    dob = st.date_input(
        "Select your Date of Birth",
        value=date(2000, 1, 1),
        min_value=date(1960, 1, 1),
        max_value=date.today()
    )

    if st.button("Calculate Age"):

        today = date.today()

        years = today.year - dob.year

        if (today.month, today.day) < (dob.month, dob.day):
            years -= 1

        months = years * 12

        days = (today - dob).days

        st.success(f"🎉 Your Age is {years} years")

        st.info(f"📅 Total Months : {months}")

        st.info(f"🗓️ Total Days : {days}")

        # Next Birthday
        next_birthday = date(today.year, dob.month, dob.day)

        if next_birthday < today:
            next_birthday = date(today.year + 1, dob.month, dob.day)

        remaining = (next_birthday - today).days

        st.warning(f"🎈 Next Birthday in {remaining} days")