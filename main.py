import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
from deep_translator import GoogleTranslator
from gtts import gTTS
import base64

# ==============================
# LOAD API KEY
# ==============================
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="🌾 Farmer Chatbot", layout="centered")

st.title("🌾 Smart Farmer Chatbot")
st.markdown("Ask your farming questions in **English or Tamil**")

# ==============================
# USER INPUT
# ==============================
user_input = st.text_input("Enter your question:")

# ==============================
# FUNCTION: GET AI RESPONSE
# ==============================
def get_ai_response(prompt):
    try:
        response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": "You are a helpful agriculture expert."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# ==============================
# FUNCTION: TEXT TO SPEECH
# ==============================
def text_to_speech(text, lang='ta'):
    tts = gTTS(text=text, lang=lang)
    file_path = "output.mp3"
    tts.save(file_path)

    audio_file = open(file_path, "rb")
    audio_bytes = audio_file.read()
    return audio_bytes

# ==============================
# PROCESS INPUT
# ==============================
if user_input:
    with st.spinner("Thinking... 🌱"):

        # Detect language & translate to English
        translated_input = GoogleTranslator(source='auto', target='en').translate(user_input)

        # Get AI response
        ai_response = get_ai_response(translated_input)

        # Translate back to Tamil
        tamil_response = GoogleTranslator(source='en', target='ta').translate(ai_response)

        # Clean unwanted symbols (**)
        tamil_response = tamil_response.replace("**", "")

    # ==============================
    # DISPLAY OUTPUT
    # ==============================
    st.subheader("🌾 Answer:")
    st.write(tamil_response)

    # ==============================
    # AUDIO OUTPUT
    # ==============================
    audio_bytes = text_to_speech(tamil_response, lang='ta')
    st.audio(audio_bytes, format='audio/mp3')