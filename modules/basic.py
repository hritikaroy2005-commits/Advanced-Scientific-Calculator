import streamlit as st
import math


def basic_calculator():

    st.header("🧮 Basic Calculator")

    num1 = st.number_input("Enter First Number", value=0.0)
    num2 = st.number_input("Enter Second Number", value=0.0)

    if "history" not in st.session_state:
        st.session_state.history = []

    operation = st.selectbox(
        "Choose Operation", # drop down
        [
            "Addition",
            "Subtraction",
            "Multiplication",
            "Division",
            "Power",
            "Modulus",
            "Floor Division",
            "Square Root",
            "Factorial",
            "Percentage",
            "Sin",
            "Cos",
            "Tan",
            "Stock Price"
        ]
    )

    if st.button("Calculate"):

        if operation == "Addition":
            result = num1 + num2

        elif operation == "Subtraction":
            result = num1 - num2

        elif operation == "Multiplication":
            result = num1 * num2

        elif operation == "Division":
            if num2 == 0:
                st.error("Cannot divide by zero")
                return
            result = num1 / num2

        elif operation == "Power":
            result = num1 ** num2

        elif operation == "Modulus":
            if num2 == 0:
                st.error("Cannot divide by zero")
                return
            result = num1 % num2

        elif operation == "Floor Division":
            if num2 == 0:
                st.error("Cannot divide by zero")
                return
            result = num1 // num2

        elif operation == "Square Root":
            if num1 < 0:
                st.error("Cannot find square root of a negative number")
                return
            result = math.sqrt(num1)

        elif operation == "Factorial":
            if num1 < 0:
                st.error("Factorial is not defined for negative numbers")
                return

            if num1 != int(num1):
                st.error("Factorial is only for whole numbers")
                return

            result = math.factorial(int(num1))

        elif operation == "Percentage":
            if num2 == 0:
                st.error("Total value cannot be zero")
                return

            result = (num1 / num2) * 100

        elif operation == "Sin":
            result = math.sin(math.radians(num1))

        elif operation == "Cos":
            result = math.cos(math.radians(num1))

        elif operation == "Tan":
            result = math.tan(math.radians(num1))

        elif operation == "Stock Price":
            import yfinance as yf

            stock = st.text_input("Enter Stock Symbol (Example: AAPL, TSLA, TCS.NS, RELIANCE.NS)")

            if stock:
                data = yf.Ticker(stock)
                info = data.history(period="1d")

            if not info.empty:
                price = info["Close"].iloc[-1]
                st.success(f"Current Price of {stock.upper()} = {price:.2f}")
        else:
            st.error("Invalid Stock Symbol")

        
        # Display Result
        if operation == "Percentage":
            st.success(f"Percentage = {result:.2f}%")

        elif operation in ["Sin", "Cos", "Tan"]:
            st.success(f"{operation}({num1}) = {result:.4f}")

        else:
            st.markdown(f"""
            <div class="result-card">
                <div class="result-title">Result</div>
                <div class="result-value">{result}</div>
            </div>
            """, unsafe_allow_html=True)

        st.session_state.history.append(
            f"{num1} {operation} {num2} = {result}"
        )

        st.markdown("---")
        st.subheader("📝 Calculation History")
        st.markdown("<br>", unsafe_allow_html=True) 

        if st.session_state.history:
            for item in reversed(st.session_state.history):
                st.markdown(
    f"""
    <div style="
        padding:10px;
        margin:8px 0;
        border-radius:10px;
        background:rgba(255,255,255,0.05);
        border:1px solid rgba(0,170,255,0.3);
    ">
        {item}
    </div>
    """,
    unsafe_allow_html=True
)
        else:
            st.info("No calculations yet.")

        if st.button("🗑️ Clear History"):
            st.session_state.history.clear()
            st.rerun()

def stock_market():

    import yfinance as yf
    import streamlit as st

    st.header("📈 Stock Market Checker")

    symbol = st.text_input(
        "Enter Stock Symbol (Example: AAPL, TSLA, TCS.NS, RELIANCE.NS)"
    )

    if st.button("Get Stock Price"):

        if symbol == "":
            st.warning("Please enter a stock symbol.")
            return

        stock = yf.Ticker(symbol)

        data = stock.history(period="1d")

        if data.empty:
            st.error("Invalid Stock Symbol")
        else:
            price = data["Close"].iloc[-1]

            st.metric(
                label=f"📈 {symbol.upper()} Current Price",
                value=f"₹ {price:.2f}"
            )
        high = data["High"].iloc[-1]
        low = data["Low"].iloc[-1]

        col1, col2 = st.columns(2)

        with col1:
            st.metric("🔺 Day High", f"₹ {high:.2f}")

        with col2:
            st.metric("🔻 Day Low", f"₹ {low:.2f}")
        history = stock.history(period="7d")

        st.subheader("📊 Last 7 Days Stock Price")

        st.line_chart(history["Close"])               

        