import streamlit as st

from modules.basic import basic_calculator, stock_market
from modules.unit_converter import unit_converter
from modules.bmi import bmi_calculator
from modules.age_calculator import age_calculator
from modules.emi import emi_calculator
from modules.gst import gst_calculator
from modules.cgpa import cgpa_calculator
from modules.currency_converter import currency_converter
from modules.loan import loan_calculator
from modules.number_system import number_system_converter
from modules.date_difference import date_difference
from modules.percentage import percentage_calculator
from modules.prime_checker import prime_checker


# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Advanced Scientific Calculator",
    page_icon="🧮",
    layout="wide"
)


# --------------------------------------------------
# DARK / LIGHT MODE
# --------------------------------------------------



bg = "#050816"
text = "#ffffff"
wave1 = "#00aaff"
wave2 = "#8b5cf6"
sidebar_bg = "rgba(8, 12, 30, 0.92)"


# --------------------------------------------------
# MAIN UI / WAVES / GLASS EFFECT
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    .stApp {{
        background: {bg};
        color: {text};
    }}

    /* FLOWING BLUE WAVE */

    .stApp::before {{
        content: "";
        position: fixed;

        width: 120%;
        height: 320px;

        top: 0;
        left: -10%;

        background: radial-gradient(
            ellipse,
            {wave1}55,
            transparent 65%
        );

        filter: blur(35px);
        opacity: 0.7;

        animation: waveMove 6s ease-in-out infinite alternate;

        pointer-events: none;
        z-index: 0;
    }}


    /* FLOWING PURPLE WAVE */

    .stApp::after {{
        content: "";
        position: fixed;

        width: 120%;
        height: 270px;

        top: 100px;
        left: -10%;

        background: radial-gradient(
            ellipse,
            {wave2}45,
            transparent 65%
        );

        filter: blur(40px);
        opacity: 0.6;

        animation: waveMove2 8s ease-in-out infinite alternate;

        pointer-events: none;
        z-index: 0;
    }}


    /* WAVE ANIMATION */

    @keyframes waveMove {{

        from {{
            transform: translateX(-8%) translateY(0px);
        }}

        to {{
            transform: translateX(8%) translateY(25px);
        }}

    }}


    @keyframes waveMove2 {{

        from {{
            transform: translateX(8%) translateY(20px);
        }}

        to {{
            transform: translateX(-8%) translateY(0px);
        }}

    }}


    /* MAIN CONTENT */

    .main {{
        position: relative;
        z-index: 2;
    }}


    /* GLASS INPUT BOXES */

    div[data-testid="stNumberInput"],
    div[data-testid="stSelectbox"],
    div[data-testid="stDateInput"] {{

        background: rgba(255, 255, 255, 0.04);

        border: 1px solid {wave1}35;

        border-radius: 14px;

        padding: 8px;

        backdrop-filter: blur(12px);

        transition: all 0.3s ease;
    }}


    div[data-testid="stNumberInput"]:hover,
    div[data-testid="stSelectbox"]:hover,
    div[data-testid="stDateInput"]:hover {{

        border-color: {wave1};

        box-shadow:
            0 0 18px {wave1}35;
    }}


    /* BUTTONS */

    .stButton > button {{

        border-radius: 12px;

        border: 1px solid {wave1}70;

        background: linear-gradient(
            135deg,
            {wave1}25,
            {wave2}25
        );

        color: {text};

        font-weight: 600;

        padding: 10px 22px;

        transition: all 0.3s ease;
    }}


    .stButton > button:hover {{

        transform: translateY(-3px);

        box-shadow:
            0 0 25px {wave1}55;

        border-color: {wave1};
    }}


    /* SIDEBAR */

    section[data-testid="stSidebar"] {{

        background: {sidebar_bg};

        backdrop-filter: blur(18px);

        border-right:
            1px solid {wave1}35;
    }}


    .sidebar-title {{

        font-size: 28px;

        font-weight: 700;

        margin-bottom: 5px;
    }}


    .sidebar-subtitle {{

        font-size: 14px;

        opacity: 0.7;

        margin-bottom: 25px;
    }}


    .sidebar-info {{

        margin-top: 25px;

        padding: 15px;

        border-radius: 15px;

        background:
            rgba(255, 255, 255, 0.05);

        border:
            1px solid {wave1}35;

        text-align: center;

        line-height: 1.8;

        backdrop-filter: blur(10px);
    }}
    /* Sidebar Menu Glow */

    section[data-testid="stSidebar"] label {{
        border-radius: 12px;
        padding: 10px;
        transition: all 0.3s ease;
    }}

    section[data-testid="stSidebar"] label:hover {{
        background: rgba(0,170,255,0.15);
        transform: translateX(4px);
    }}

/* Sidebar Card Glow */

.sidebar-info {{
    box-shadow: 0 0 20px rgba(0,170,255,0.15);
}}


    /* SIDEBAR NAVIGATION */

    section[data-testid="stSidebar"]
    div[role="radiogroup"] {{
        gap: 8px
    }}

    div[role="radiogroup"] > label > div:first-child {{
        display: none;
    }}

    div[role="radiogroup"] label {{
        padding: 8px 12px;
        border-radius: 10px;
        transition: 0.3s;

        }}

    div[role="radiogroup"] label:hover {{
        background: rgba(0,170,255,0.15);
    }}

    section[data-testid="stSidebar"] label:hover {{

        background:
            {wave1}18;

        transform:
            translateX(4px);
    }}


    /* HEADINGS */

    h1, h2, h3 {{

        position: relative;

        z-index: 2;
    }}


    /* --------------------------------------------------
       HERO CARD
       -------------------------------------------------- */

    .hero-card {{

        position: relative;

        z-index: 2;

        padding: 30px;

        margin-bottom: 30px;

        border-radius: 24px;

        background:
            linear-gradient(
                135deg,
                {wave1}18,
                {wave2}15
            );

        border:
            1px solid {wave1}35;

        backdrop-filter: blur(18px);

        box-shadow:
            0 10px 40px rgba(0, 0, 0, 0.15);
    }}


    .hero-small {{

        font-size: 13px;

        letter-spacing: 2px;

        color: {wave1};

        font-weight: 700;

        margin-bottom: 8px;
    }}


    .hero-title {{

        font-size: 38px;

        font-weight: 800;

        margin-bottom: 8px;
    }}
   

    .hero-text {{

        font-size: 16px;

        opacity: 0.7;
    }}


    .result-card {{
    padding: 20px;
    border-radius: 18px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(0,170,255,0.25);
    backdrop-filter: blur(15px);
    box-shadow: 0 0 25px rgba(0,170,255,0.15);
    margin-top: 15px;
    text-align: center;
}}

.result-title {{
    font-size: 16px;
    opacity: 0.8;
}}

.result-value {{
    font-size: 32px;
    font-weight: 700;
    color: #00aaff;
}}

.clear-btn button {{
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(135deg,#ff4d6d,#ff6b6b);
    color: white;
    font-weight: 600;
}}

/* Animated Wave Background */
.wave-bg {{
    position: fixed;
    top: 0;
    left: -50%;
    width: 200%;
    height: 100%;
    z-index: -1;

    background:
        radial-gradient(circle at 20% 50%, rgba(0,170,255,0.15), transparent 30%),
        radial-gradient(circle at 80% 50%, rgba(139,92,246,0.15), transparent 30%);

    animation: waveMove 8s ease-in-out infinite alternate;
}}

@keyframes waveMove {{
    from {{
        transform: translateX(-5%);
    }}
    to {{
        transform: translateX(5%);
    }}
}}
.main {{
    background: transparent !important;
}}

.stApp {{
    background: linear-gradient(
        135deg,
        #020617,
        #071a3a,
        #020617
    );
}}

</style>
""",
unsafe_allow_html=True
)



# --------------------------------------------------
# SIDEBAR HEADER
# --------------------------------------------------

st.sidebar.markdown("""
<div style="
    padding:18px;
    border-radius:20px;
    background:rgba(10,20,50,0.6);
    border:1px solid rgba(0,170,255,0.25);
">

<h2 style="
margin:0;
color:#00aaff;
text-align:center;
">
🧮 Smart CalAI
</h2>

<p style="
margin-top:8px;
color:white;
font-size:14px;
text-align:center;
">
Hritika Roy<br>
AIML Student 🎓
</p>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# NAVIGATION
# ---------------------------



# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------


page = st.sidebar.radio(
    "Choose a Feature",
    [
        "🧮 Calculator",
        "📈 Stock Market",
        "📏 Unit Converter",
        "🩺 BMI Calculator",
        "🎂 Age Calculator",
        "💰 EMI Calculator",
        "🧾 GST Calculator",
        "🎓 CGPA Calculator",
        "💱 Currency Converter",
        "🏦 Loan Calculator",
        "🔢 Number System Converter",
        "📅 Date Difference",
        "📊 Percentage Calculator",
        "🔢 Prime & Factor Checker",
    ]
)
st.sidebar.markdown("""
<div style="
    margin-top:20px;
    padding:16px;
    border-radius:18px;
    background:rgba(255,255,255,0.04);
    border:1px solid rgba(0,170,255,0.2);
    box-shadow:0 0 20px rgba(0,170,255,0.15);
    backdrop-filter:blur(10px);
">

<h4 style="margin:0;color:white;">Hritika Roy</h4>

<p style="
margin-top:5px;
font-size:13px;
color:#cbd5e1;
">
AIML Student 🎓
</p>

<p style="
font-size:12px;
color:#94a3b8;
">
Building Smart Solutions<br>
with Python & Streamlit 💙
</p>

</div>
""", unsafe_allow_html=True)


st.markdown("""
<h1 style='font-size:55px;
font-weight:800;
margin-bottom:0;
background: linear-gradient(90deg,#00aaff,#8b5cf6);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;'>
🌊 Advanced Scientific Calculator
</h1>
""", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:20px;
opacity:0.8;
margin-top:-10px;'>
Calculate • Analyze • Convert
</p>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------




# --------------------------------------------------
# CALCULATOR PAGES
# --------------------------------------------------

if page == "🧮 Calculator":

    basic_calculator()


elif page == "📈 Stock Market":

    stock_market()


elif page == "📏 Unit Converter":

    unit_converter()


elif page == "🩺 BMI Calculator":

    bmi_calculator()


elif page == "🎂 Age Calculator":

    age_calculator()


elif page == "💰 EMI Calculator":

    emi_calculator()


elif page == "🧾 GST Calculator":

    gst_calculator()


elif page == "🎓 CGPA Calculator":

    cgpa_calculator()


elif page == "💱 Currency Converter":

    currency_converter()


elif page == "🏦 Loan Calculator":

    loan_calculator()


elif page == "🔢 Number System Converter":

    number_system_converter()


elif page == "📅 Date Difference":

    date_difference()


elif page == "📊 Percentage Calculator":

    percentage_calculator()


elif page == "🔢 Prime & Factor Checker":

    prime_checker()