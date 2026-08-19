import streamlit as st
from datetime import date

def date_difference():

    st.header("📅 Date Difference Calculator")

    start_date = st.date_input(
        "Start Date",
        value=date.today()
    )

    end_date = st.date_input(
        "End Date",
        value=date.today()
    )

    if st.button("Calculate Difference"):

        if end_date >= start_date:

            difference = end_date - start_date

            days = difference.days

            years = days // 365
            remaining_days = days % 365

            months = remaining_days // 30
            remaining_days = remaining_days % 30

            st.success(
                f"📅 Difference = {years} Years, "
                f"{months} Months, {remaining_days} Days"
            )

            st.info(f"🗓️ Total Days = {days}")

        else:

            st.error("❌ End Date must be after Start Date.")