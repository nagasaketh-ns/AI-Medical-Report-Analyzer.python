import streamlit as st
from PIL import Image
import google.generativeai as genai

API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)

LANG_TEXT = {
    "English": {"title": "📋 AI Medical Report Analyzer - Gemini 3.6", "upload": "Upload ANY Report (CBC, BP, Sugar, Cancer, HIV)", "btn": "Analyze in"},
    "Telugu": {"title": "📋 AI వైద్య నివేదిక - Gemini 3.6", "upload": "ఏదైనా రిపోర్ట్ అప్‌లోడ్ చేయండి", "btn": "విశ్లేషించు"},
    "Tamil": {"title": "📋 AI மருத்துவ அறிக்கை - Gemini 3.6", "upload": "ஏதேனும் அறிக்கையை பதிவேற்றவும்", "btn": "பகுப்பாய்வு செய்"},
    "Hindi": {"title": "📋 AI मेडिकल रिपोर्ट - Gemini 3.6", "upload": "कोई भी रिपोर्ट अपलोड करें", "btn": "विश्लेषण करें"}
}

def get_ai_analysis(img, language):
    # NUVVU ADIGINA GEMINI 3.6 FLASH MODEL RAA!
    model = genai.GenerativeModel('gemini-3.6-flash')

    prompt = f"""
    You are ChatGPT medical expert. Read this medical report image.
    Task: Analyze EVERY abnormal value (Patient Value vs Normal Range).
    Give for each:
    1. Test Name
    2. Normal Range vs Patient Value
    3. Status - LOW or HIGH
    4. Simple 5th class kid explanation in {language} - why it happened, what problem it causes
    5. Foods to eat / avoid in {language}
    6. General medicine type (say CONSULT DOCTOR FIRST)

    Language MUST be {language} only. If Telugu, write full Telugu.
    Use emojis and clear headings.
    End with DISCLAIMER: EDUCATIONAL ONLY.
    """
    response = model.generate_content([prompt, img])
    return response.text

st.set_page_config(layout="centered")
lang = st.selectbox("🌐 Language / భాష", ["English", "Telugu", "Tamil", "Hindi"])
t = LANG_TEXT[lang]

st.title(t["title"])
file = st.file_uploader(t["upload"], type=["jpg","png","jpeg"])

if file:
    img = Image.open(file)
    st.image(img, width=400)
    if st.button(f"🔍 {t['btn']} {lang} (Gemini 3.6)", use_container_width=True):
        with st.spinner(f"Gemini 3.6 thinking in {lang}..."):
            try:
                result = get_ai_analysis(img, lang)
                st.success("Gemini 3.6 Analysis Ready!")
                st.markdown(result)
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("If error says model not found, change model name to 'gemini-2.5-flash' or 'gemini-1.5-flash' in line 18")
