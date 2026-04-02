import streamlit as st
import numpy as np
import pickle

st.set_page_config(page_title="CardioScan", page_icon="🫀", layout="wide")

# 🎨 PROFESSIONAL MEDICAL UI
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* 🌐 FULL BACKGROUND */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #eaf4ff, #f8fbff);
}

/* REMOVE HEADER */
[data-testid="stHeader"], footer {
    display: none;
}

/* 🧊 MAIN CONTAINER */
.main .block-container {
    max-width: 1100px;
    margin-top: 2rem;
    padding: 2.5rem;
    background: white;
    border-radius: 18px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.08);
}

/* 🫀 TITLE */
h1 {
    text-align: center;
    color: #1e3a8a;
    font-weight: 600;
    margin-bottom: 0.3rem;
}

/* subtitle */
.subtitle {
    text-align:center;
    color:#64748b;
    font-size:0.95rem;
    margin-bottom:2rem;
}

/* 🧩 SECTION BOX */
.section-box {
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 15px;
    background: #f9fbff;
    border: 1px solid #e5ecf6;
}

/* section title */
.section {
    font-size:0.8rem;
    font-weight:600;
    color:#0f766e;
    margin-bottom:10px;
}

/* ✨ INPUT STYLE */
input, div[data-baseweb="select"] > div {
    border-radius:10px !important;
    border:1.5px solid #dbeafe !important;
    background:#fff !important;
}

/* focus */
input:focus {
    border-color:#2563eb !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.15) !important;
}

/* 🎯 BUTTON */
[data-testid="stButton"] > button {
    width:100%;
    background: linear-gradient(135deg,#2563eb,#0f766e);
    color:white;
    border:none;
    border-radius:12px;
    padding:0.9rem;
    font-size:1.05rem;
    margin-top:1.5rem;
}

/* hover */
[data-testid="stButton"] > button:hover {
    opacity:0.9;
    transform: translateY(-1px);
}
</style>
""", unsafe_allow_html=True)

# 🫀 HEADER
st.markdown("<h1>🫀 CardioScan</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI-powered heart disease risk assessment system</p>', unsafe_allow_html=True)

# 👤 DEMOGRAPHICS
st.markdown('<div class="section-box">', unsafe_allow_html=True)
st.markdown('<div class="section">👤 Patient Information</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
age     = c1.number_input("Age", 1, 100)
gender  = c2.selectbox("Gender", ["Male", "Female"])
smoking = c3.selectbox("Smoking", ["No", "Yes"])

st.markdown('</div>', unsafe_allow_html=True)

# 💓 VITALS
st.markdown('<div class="section-box">', unsafe_allow_html=True)
st.markdown('<div class="section">💓 Vital Signs</div>', unsafe_allow_html=True)

c4, c5, c6 = st.columns(3)
bp          = c4.number_input("Blood Pressure (mmHg)", 80, 200)
heart_rate  = c5.number_input("Heart Rate (bpm)", 50, 200)
cholesterol = c6.number_input("Cholesterol (mg/dL)", 100, 400)

st.markdown('</div>', unsafe_allow_html=True)

# 🧘 LIFESTYLE
st.markdown('<div class="section-box">', unsafe_allow_html=True)
st.markdown('<div class="section">🧘 Lifestyle & Health</div>', unsafe_allow_html=True)

c7, c8, c9 = st.columns(3)
blood_sugar = c7.number_input("Blood Sugar (mg/dL)", 70, 200)
stress      = c8.number_input("Stress Level (1–10)", 1, 10)
exercise    = c9.number_input("Exercise (hrs/week)", 0, 10)

st.markdown('</div>', unsafe_allow_html=True)

# 🧬 EXTRA
st.markdown('<div class="section-box">', unsafe_allow_html=True)
st.markdown('<div class="section">🧬 Additional Indicators</div>', unsafe_allow_html=True)

c10, c11 = st.columns(2)
bmi  = c10.number_input("BMI", 10.0, 60.0)
sleep_hrs = c11.number_input("Sleep Hours", 1, 12)

st.markdown('</div>', unsafe_allow_html=True)

# 🔍 PREDICT
if st.button("🔍 Analyze Heart Risk"):

    try:
        model  = pickle.load(open("heart_model.pkl", "rb"))
        scaler = pickle.load(open("scaler.pkl", "rb"))

        data = np.array([[age, 1 if gender=="Male" else 0, cholesterol, bp,
                          heart_rate, 1 if smoking=="Yes" else 0, 0,
                          exercise, 0, 0, 0, stress, blood_sugar, 0, 0]])

        pred = model.predict(scaler.transform(data))[0]

        st.markdown("---")

        if pred == 1:
            st.error("⚠️ High Risk — Please consult a cardiologist")
        else:
            st.success("✅ Low Risk — Your heart health is stable")

    except:
        st.warning("⚙️ Make sure 'heart_model.pkl' and 'scaler.pkl' are in the same folder")