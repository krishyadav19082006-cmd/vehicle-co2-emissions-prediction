import streamlit as st
import joblib
import numpy as np

# ──────────────────────────────────────────────
# Page Config
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Prediction for a Greener Tomorrow",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ──────────────────────────────────────────────
# Custom CSS (UNCHANGED - YOUR UI)
# ──────────────────────────────────────────────
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0b1120 0%, #162447 50%, #0b1120 100%);
        background-attachment: fixed;
    }
    blockquote, p, span, label, div, h1, h2, h3, h4, h5, h6 {
        color: #e0e6ed !important;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .main-title {
        text-align: center;
        padding-top: 20px;
    }
    .main-title h1 {
        font-size: 2.4rem !important;
        font-weight: 800 !important;
        background: linear-gradient(90deg, #00e676, #69f0ae, #00e676);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .main-title p {
        font-size: 1.05rem !important;
        color: #90a4ae !important;
    }

    .card {
        background: rgba(22, 36, 71, 0.85);
        border-radius: 16px;
        padding: 28px 30px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    }

    .summary-box {
        background: rgba(13, 27, 54, 0.9);
        border-radius: 12px;
        padding: 16px 20px;
    }

    .stButton > button {
        background: linear-gradient(135deg, #c62828, #e53935) !important;
        color: white !important;
        border-radius: 12px !important;
        font-weight: bold;
    }

    .result-box {
        background: rgba(0,105,62,0.25);
        border-radius: 14px;
        padding: 20px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# FIXED MODEL LOADING
# ──────────────────────────────────────────────
@st.cache_resource
def load_model():
    model = joblib.load("best_fuel_model.pkl")

    # Safety check (prevents your error)
    if not hasattr(model, "predict"):
        st.error("❌ Wrong file loaded! Please re-save your model using joblib.")
        st.stop()

    return model

model = load_model()

# ──────────────────────────────────────────────
# TITLE
# ──────────────────────────────────────────────
st.markdown("""
<div class="main-title">
    <h1>🌍 Smart Prediction for a Greener Tomorrow</h1>
    <p>Fuel Consumption & CO₂ Emission Prediction</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# LAYOUT
# ──────────────────────────────────────────────
left_col, right_col = st.columns(2)

# ================= LEFT =================
with left_col:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    engine_size = st.slider("Engine Size (L)", 1.0, 8.0, 2.0, 0.1)
    cylinders = st.slider("Cylinders", 2, 16, 4)
    fuel_consumption = st.slider("Fuel Consumption", 4.0, 30.0, 8.5, 0.1)

    st.markdown(f"""
    <div class="summary-box">
        Engine: {engine_size} L <br>
        Cylinders: {cylinders} <br>
        Fuel: {fuel_consumption} L/100km
    </div>
    """, unsafe_allow_html=True)

    predict = st.button("🚀 Predict CO₂ Emission")

    if predict:
        X = np.array([[engine_size, cylinders, fuel_consumption]])
        pred = model.predict(X)[0]

        st.markdown(f"""
        <div class="result-box">
            <h3>Predicted CO₂</h3>
            <h1>{pred:.2f}</h1>
            g/km
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ================= RIGHT =================
with right_col:
    st.markdown("""
    <div class="card">
        <h3>🤖 About Model</h3>
        <p>This ML model predicts CO₂ emissions using engine data.</p>
    </div>

    <div class="card">
        <h3>🌱 Tips</h3>
        <ul>
            <li>Drive smoothly</li>
            <li>Maintain vehicle</li>
            <li>Reduce fuel usage</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
