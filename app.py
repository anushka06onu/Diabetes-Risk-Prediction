import streamlit as st
import pandas as pd
import joblib
import numpy as np
import time

# --- LOAD MODELS ---
try:
    model = joblib.load('model/diabetes_model.pkl')
    scaler = joblib.load('model/scaler.pkl')
    features = joblib.load('model/features.pkl')
except Exception as e:
    st.error(f"Error loading models: {e}")
    st.stop()

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="GlucaGuard AI",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- THEME STATE ---
if 'theme' not in st.session_state:
    st.session_state.theme = 'dark'

def toggle_theme():
    st.session_state.theme = 'light' if st.session_state.theme == 'dark' else 'dark'

# --- THEME COLORS (Global for all sections) ---
theme = st.session_state.theme
if theme == 'dark':
    bg_color = "#0f172a"
    card_bg = "#1e293b"
    text_color = "#f8fafc"
    accent_color = "#38bdf8"
    border_color = "#334155"
    input_bg = "#334155"
else:
    bg_color = "#ffffff"
    card_bg = "#f8fafc"
    text_color = "#0f172a"
    accent_color = "#0284c7"
    border_color = "#cbd5e1"
    input_bg = "#ffffff"

# --- CUSTOM CSS ---
def local_css():
    st.markdown(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Outfit:wght@400;700&display=swap');
        
        .stApp {{
            background-color: {bg_color} !important;
            font-family: 'Inter', sans-serif;
            color: {text_color} !important;
        }}
        
        h1, h2, h3, h4, h5, h6, p, span, label, .stMarkdown {{
            color: {text_color} !important;
        }}

        [data-testid="stWidgetLabel"] p {{
            color: {text_color} !important;
            font-weight: 600 !important;
        }}

        input {{
            color: {text_color} !important;
            background-color: {input_bg} !important;
        }}
        
        .stSelectbox div[role="button"], .stNumberInput input {{
            color: {text_color} !important;
            background-color: {input_bg} !important;
            border-color: {border_color} !important;
        }}
        
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: {card_bg} !important;
            border: 1px solid {border_color} !important;
            border-radius: 20px !important;
            padding: 20px !important;
            margin-bottom: 20px !important;
        }}
        
        .hero-title {{
            font-family: 'Outfit', sans-serif;
            font-size: clamp(2rem, 8vw, 3.5rem);
            font-weight: 700;
            background: linear-gradient(90deg, {accent_color}, #818cf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.2;
        }}
        
        .stButton>button {{
            background: linear-gradient(90deg, {accent_color}, #6366f1) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 12px 24px !important;
            width: 100% !important;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
        }}
        
        div[data-testid="stToggle"] > label > div > div:first-child {{
            background-color: #1e40af !important;
        }}
        div[data-testid="stToggle"] > label > div > div:first-child > div {{
            background-color: white !important;
        }}
        div[data-testid="stToggle"] > label > div[aria-checked="true"] > div:first-child {{
            background-color: #ef4444 !important;
        }}

        @media (max-width: 768px) {{
            [data-testid="column"] {{
                width: 100% !important;
                flex: 1 1 100% !important;
                min-width: 100% !important;
            }}
            .hero-title, .sub-text {{ text-align: center; }}
        }}

        #MainMenu, footer, header {{visibility: hidden;}}

        .custom-footer {{
            text-align: center;
            opacity: 0.8;
            padding: 2rem 1rem;
            font-size: 0.85rem;
            border-top: 1px solid {border_color};
            margin-top: 2rem;
        }}
        </style>
    """, unsafe_allow_html=True)

local_css()

# --- HEADER ---
tc1, tc2 = st.columns([6, 1])
with tc1:
    st.markdown('<h1 class="hero-title">GlucaGuard AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-text" style="font-size: 1.1rem; opacity: 0.8; margin-top: -10px;">Advanced Machine Learning Screening Platform</p>', unsafe_allow_html=True)
with tc2:
    st.button("🌓 Mode", on_click=toggle_theme)

st.markdown("---")

# --- MAIN FORM ---
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    with st.container(border=True):
        st.markdown("### 📋 Clinical Indicators")
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("Age", 1, 110, 45, key="age_input")
        with c2:
            gender = st.selectbox("Gender", ["Male", "Female"], key="gender_input")
        
        st.markdown("#### Symptom Checklist")
        symptoms_list = [
            "Polyuria", "Polydipsia", "sudden weight loss", "weakness", 
            "Polyphagia", "Genital thrush", "visual blurring", "Itching", 
            "Irritability", "delayed healing", "partial paresis", "muscle stiffness", 
            "Alopecia", "Obesity"
        ]
        
        symptom_inputs = {}
        sc1, sc2 = st.columns(2)
        for i, s in enumerate(symptoms_list):
            with sc1 if i % 2 == 0 else sc2:
                symptom_inputs[s] = st.toggle(s.replace("_", " ").title(), key=f"s_{s}")

with col2:
    with st.container(border=True):
        st.markdown("### 🎯 AI Results")
        st.write("Submit indicators to calculate the clinical risk factor.")
        
        if st.button("🚀 Execute Screening"):
            input_dict = {'Age': age, 'Gender': 1 if gender == "Male" else 0}
            for s in symptoms_list:
                input_dict[s] = 1 if symptom_inputs[s] else 0
            
            input_df = pd.DataFrame([input_dict])[features]
            input_scaled = scaler.transform(input_df)
            
            with st.spinner("Analyzing physiological patterns..."):
                time.sleep(1)
                prediction = model.predict(input_scaled)[0]
                prob = model.predict_proba(input_scaled)[0]
                conf = prob[1] if prediction == 1 else prob[0]
                
                st.divider()
                if prediction == 1:
                    st.markdown("<h2 style='color: #ef4444 !important; font-size: 1.5rem;'>⚠️ High Risk Probability</h2>", unsafe_allow_html=True)
                    st.metric("Risk Confidence", f"{conf*100:.1f}%")
                    st.error("Clinical verification (HbA1c/FBG) is strongly recommended.")
                else:
                    st.markdown("<h2 style='color: #10b981 !important; font-size: 1.5rem;'>✅ Low Risk Probability</h2>", unsafe_allow_html=True)
                    st.metric("Absence Probability", f"{conf*100:.1f}%")
                    st.success("Maintain a healthy lifestyle and regular health checkups.")
        else:
            st.info("System Standby. Awaiting clinical data entry.")

# --- FOOTER ---
st.markdown(f"""
    <div class="custom-footer">
        <p><b>GlucaGuard v2.7.0 | Advanced Neural Screening</b></p>
        <p>
            Developed by <a href="https://fatehahossainanushka.vercel.app/" style="color: {accent_color}; text-decoration: none; font-weight: 700;" target="_blank">Fateha Hossain Anushka</a>
        </p>
        <p style="opacity: 0.6; font-size: 0.8rem; margin-top: 10px;">
            Accuracy: 99.1% | Dataset: Sylhet Diabetes Hospital (UCI)
        </p>
    </div>
""", unsafe_allow_html=True)
