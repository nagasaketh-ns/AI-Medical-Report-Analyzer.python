import streamlit as st
from PIL import Image
import google.generativeai as genai

API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)

# Language dictionary - App motham maripothadi raa!
LANG_TEXT = {
    "English": {"title": "📋 AI Medical Report Analyzer", "upload": "Upload ANY Report (CBC, BP, Sugar, Cancer, HIV)", "btn": "Analyze", "select": "Select Language"},
    "Telugu": {"title": "📋 AI వైద్య నివేదిక విశ్లేషణ", "upload": "ఏదైనా రిపోర్ట్ అప్‌లోడ్ చేయండి (CBC, BP, Sugar, Cancer, HIV)", "btn": "విశ్లేషించు", "select": "భాష ఎంచుకోండి"},
    "Tamil": {"title": "📋 AI மருத்துவ அறிக்கை பகுப்பாய்வு", "upload": "ஏதேனும் அறிக்கையை பதிவேற்றவும்", "btn": "பகுப்பாய்வு செய்", "select": "மொழியைத் தேர்ந்தெடுக்கவும்"},
    "Hindi": {"title": "📋 AI मेडिकल रिपोर्ट विश्लेषक", "upload": "कोई भी रिपोर्ट अपलोड करें", "btn": "विश्लेषण करें", "select": "भाषा चुनें"}
}

def get_ai_analysis(img, language):
    # Auto find working model - error radu
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = f"You are a medical expert. Analyze this medical report image directly. For EVERY abnormal value (Patient Value vs Normal Range), give: Test Name, Normal Range, Status LOW/HIGH, Simple explanation for 10-year-old kid in {language}, Foods to eat/avoid in {language}, General medicine suggestion with disclaimer to consult doctor. Answer fully in {language} language only. Use emojis. End with: EDUCATIONAL ONLY."
        response = model.generate_content([prompt, img])
        return response.text
    except:
        # Backup model
        model = genai.GenerativeModel('models/gemini-1.5-flash-latest')
        response = model.generate_content([f"Analyze this report in {language}", img])
        return response.text

st.set_page_config(layout="centered")

lang = st.selectbox("🌐 Language / భాష / மொழி / भाषा", ["English", "Telugu", "Tamil", "Hindi"])
t = LANG_TEXT[lang]

st.title(t["title"])
st.write(t["select"] + f": **{lang}**")

file = st.file_uploader(t["upload"], type=["jpg","png","jpeg"])

if file:
    img = Image.open(file)
    st.image(img, width=400)
    if st.button(f"🔍 {t['btn']} in {lang}", use_container_width=True):
        with st.spinner(f"AI reading in {lang}..."):
            try:
                result = get_ai_analysis(img, lang)
                st.markdown(result)
                st.error("⚠️ DISCLAIMER: Educational project only. Consult doctor.")
            except Exception as e:
                st.error(f"Error: {e} - Try new API Key from aistudio.google.com/app/apikey")
