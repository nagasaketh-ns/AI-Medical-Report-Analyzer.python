import streamlit as st
from PIL import Image
import google.generativeai as genai

API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)

def get_ai_analysis(img, language):
    model = genai.GenerativeModel('gemini-2.0-flash')
    prompt = f"""
    You are a medical AI. Read this medical report image directly.
    For EVERY abnormal value, give: Test Name, Normal Range, Status LOW/HIGH,
    Simple 5th class explanation in {language}, Foods to eat/avoid in {language},
    General medicine type with DISCLAIMER to consult doctor.
    Answer in {language} only. Use emojis.
    End with: EDUCATIONAL ONLY, Consult Doctor.
    """
    response = model.generate_content([prompt, img])
    return response.text

st.set_page_config(layout="centered")
st.title("📋 AI Medical Report Analyzer")

lang = st.selectbox("Language / భాష", ["English", "Telugu", "Tamil", "Hindi"])
file = st.file_uploader("Upload ANY Report", type=["jpg","png","jpeg"])

if file:
    img = Image.open(file)
    st.image(img, width=400)
    if st.button(f"🔍 Analyze in {lang}", use_container_width=True):
        with st.spinner("AI reading..."):
            result = get_ai_analysis(img, lang)
            st.markdown(result)
