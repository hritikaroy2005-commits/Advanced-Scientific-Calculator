import streamlit as st

def gst_calculator():

    st.header("🧾 GST Calculator")

    amount = st.number_input("Enter Amount (₹)", min_value=0.0, value=1000.0)

    gst = st.selectbox(
        "GST Rate (%)",
        [2, 5, 6, 10, 12, 18, 28]
    )

    if st.button("Calculate GST"):

        gst_amount = amount * gst / 100
        total = amount + gst_amount

        st.success(f"GST Amount = ₹ {gst_amount:.2f}")
        st.info(f"Total Amount = ₹ {total:.2f}")