import streamlit as st
import pytesseract
from PIL import Image
import google.generativeai as genai
from deep_translator import GoogleTranslator

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# --- PASTE YOUR API KEY HERE ---
API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)

UI = {
    "en": {"title": "AI Medical Report Analyzer - Any Report", "upload": "Upload ANY Medical Report", "btn": "Analyze My Report", "lang_name": "English"},
    "te": {"title": "AI వైద్య నివేదిక విశ్లేషకుడు", "upload": "ఏదైనా నివేదికను అప్‌లోడ్ చేయండి", "btn": "నా నివేదికను విశ్లేషించు", "lang_name": "Telugu"},
    "ta": {"title": "AI மருத்துவ அறிக்கை பகுப்பாய்வி", "upload": "அறிக்கையை பதிவேற்றவும்", "btn": "பகுப்பாய்வு செய்", "lang_name": "Tamil"},
    "hi": {"title": "AI मेडिकल रिपोर्ट विश्लेषक", "upload": "रिपोर्ट अपलोड करें", "btn": "विश्लेषण करें", "lang_name": "Hindi"},
}

def get_chatgpt_analysis(report_text, language):
    model = genai.GenerativeModel('gemini-3.6-flash')
    prompt = f"""
    You are a friendly medical report explainer for college project. User uploaded a medical report text.
    Report Text: {report_text}

    Your task:
    1. Read the entire report, understand ALL tests, numbers, tables. Don't depend on keywords. Even if it's a BP chart, CBC, Sugar, Thyroid, HIV, Cancer, Cold, Fever - understand it like ChatGPT.
    2. Find which values are Low / High / Abnormal by comparing with normal ranges in the report or general medical knowledge.
    3. Give answer in this EXACT format in {language} language (if language is Telugu, write in Telugu mixed English, same for Tamil/Hindi):

    Found: [Test Name in English]
    Normal Range: [range]
    Status: [Low/High/Normal/Abnormal]
    What is the Problem? (Simple 5th class level explanation in {language}):
    [Explain like I'm 10 years old]
    General Medicine & Food Suggestion in {language}:
    [Foods to eat, Foods to avoid, Habits, and general medicine names with disclaimer Consult Doctor]

    If report has multiple abnormal tests, give separate section for each abnormal test.
    If report is like BP chart with Morning/Evening values, calculate average and say if BP is high/low.
    Don't say 'no keyword found'. You MUST analyze any report like ChatGPT.

    At end add: DISCLAIMER: EDUCATIONAL PROJECT ONLY, Consult doctor.
    """
    response = model.generate_content(prompt)
    return response.text

st.set_page_config(layout="centered")
lang_choice = st.selectbox("Language / భాష / மொழி / भाषा", ["English", "Telugu", "Tamil", "Hindi"])
code = {"English":"en", "Telugu":"te", "Tamil":"ta", "Hindi":"hi"}[lang_choice]
T = UI[code]

st.title(f"📋 {T['title']} - {T['lang_name']}")
file = st.file_uploader(T['upload'], type=["jpg","png","jpeg"])

if file:
    img = Image.open(file)
    st.image(img, width=400)
    text = pytesseract.image_to_string(img)
    with st.expander("Extracted Text / సంగ్రహించిన పాఠం"):
        st.text(text)

    if st.button(f"🔍 {T['btn']}", use_container_width=True):
        if "PASTE_YOUR" in API_KEY:
            st.error("Rey Nani! API Key marchaledu raa. Paine API_KEY lo nee Gemini Key paste cheyyi!")
        else:
            with st.spinner("AI is thinking like ChatGPT..."):
                try:
                    result = get_chatgpt_analysis(text, T['lang_name'])
                    st.markdown(result)
                except Exception as e:
                    st.error(f"AI Error: {e}. Check API Key and Internet.")

