import streamlit as st
import os
import speech_recognition as sr
from dotenv import load_dotenv
from groq import Groq
from deep_translator import GoogleTranslator
from gtts import gTTS
import re

# ==================================================
# LOAD ENV VARIABLES
# ==================================================
load_dotenv("key.env")

GROQ_API_KEY = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY is not configured.")
    st.stop()
# ==================================================
# STREAMLIT CONFIG
# ==================================================
st.set_page_config(
    page_title="Farmer Voice Chatbot",
    page_icon="🌾",
    layout="centered"
)

# ==================================================
# GROQ CLIENT
# ==================================================
client = Groq(api_key=GROQ_API_KEY)

# ==================================================
# LANGUAGE MAPS
# ==================================================
speech_lang_map = {
    "English": "en-IN",
    "Hindi": "hi-IN",
    "Tamil": "ta-IN",
    "Telugu": "te-IN",
    "Kannada": "kn-IN"
}

tts_lang_map = {
    "English": "en",
    "Hindi": "hi",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn"
}

# ==================================================
# SESSION STATE
# ==================================================
if "user_text" not in st.session_state:
    st.session_state.user_text = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ==================================================
# SIDEBAR
# ==================================================
st.sidebar.title("💬 Chat History")

if st.sidebar.button("🗑 Clear History"):
    st.session_state.chat_history = []

if len(st.session_state.chat_history) == 0:
    st.sidebar.write("No conversations yet")

for chat in st.session_state.chat_history:
    st.sidebar.markdown(f"**👨‍🌾 You:** {chat['question']}")
    st.sidebar.markdown(f"**🤖 Bot:** {chat['answer']}")
    st.sidebar.markdown("---")

# ==================================================
# FUNCTIONS
# ==================================================
def listen(language):
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            st.info("🎤 Listening... Speak now")
            audio = recognizer.listen(source, timeout=5)

        text = recognizer.recognize_google(
            audio,
            language=speech_lang_map[language]
        )
        return text
    except:
        return ""

def translate(text, source, target):
    if not text or not text.strip():
        return ""

    if source == target:
        return text

    return GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

# Remove markdown symbols for clean TTS
def clean_text_for_tts(text):
    return re.sub(r'[*_`#]', '', text)

# ==================================================
# UI
# ==================================================
st.title("🌾 Voice-Based Farmer Assistance Chatbot")

st.image("pngtree-happy-farmer-working-in-paddy-field-png-image_11949131.png", width=150)

language = st.selectbox(
    "🌐 Select Language",
    ["English", "Hindi", "Tamil", "Telugu", "Kannada"]
)

col1, col2 = st.columns(2)

with col1:
    st.session_state.user_text = st.text_input(
        "✍️ Or Type Your Question",
        value=st.session_state.user_text
    )

with col2:
    if st.button("🎤 Speak"):
        spoken_text = listen(language)
        if spoken_text:
            st.session_state.user_text = spoken_text
            st.success(f"You said: {spoken_text}")

# ==================================================
# MAIN LOGIC
# ==================================================
if st.button("✅ Get Answer"):

    if st.session_state.user_text.strip() == "":
        st.warning("Please type or speak a question")

    else:
        col1, col2 = st.columns([1, 8])

        with col1:
            st.image("pngtree-happy-farmer-working-in-paddy-field-png-image_11949131.png", width=70)

        with col2:
            st.markdown("**👨‍🌾 Farmer:**")
            st.write(st.session_state.user_text)

        with st.spinner("🤖 Thinking..."):

        
            # Translate to English
            if language == "English":
                question_en = st.session_state.user_text
            else:
                question_en = translate(
                    st.session_state.user_text,
                    speech_lang_map[language][:2],
                    "en"
                )

            # AI Response
            try:
                response = client.chat.completions.create(
                     model="openai/gpt-oss-120b",
                     messages=[
                         {
                             "role": "system",
                             "content": "You are an expert agricultural assistant. Give simple practical advice for Indian farmers."
                        },
                        {
                            "role": "user",
                            "content": question_en
                        }
                    ],
                    temperature=0.7,
                    max_completion_tokens=1024
                )
                answer_en = response.choices[0].message.content
            except Exception as e:
                st.error(f"Groq API Error: {type(e).__name__}")
                st.error(str(e))
                st.stop()
            

            # Translate back
            if language == "English":
                final_answer = answer_en
            else:
                try:
                    if language == "English":
                        final_answer = answer_en
                    else:
                        final_answer = translate(
                            answer_en,
                            "en",
                            tts_lang_map[language]
                        )
                except Exception as e:
                    st.warning(f"Translation failed. Showing English response instead.")
                    final_answer = answer_en

            col1, col2 = st.columns([1, 8])

            with col1:
                st.image("pngtree-happy-farmer-working-in-paddy-field-png-image_11949131.png", width=70)

            with col2:
                st.markdown("**🤖 Farmer Assistant:**")
                st.success(final_answer)

            # Save history
            st.session_state.chat_history.append({
                "question": st.session_state.user_text,
                "answer": final_answer
            })

            # TEXT TO SPEECH
            try:
                clean_text = clean_text_for_tts(final_answer)

                tts = gTTS(
                    text=clean_text,
                    lang=tts_lang_map[language]
                )
                tts.save("response.mp3")
                st.audio("response.mp3")

            except:
                st.warning("⚠ Unable to generate voice output.")

# ==================================================
# FOOTER
# ==================================================
st.markdown("---")
st.caption("AI-Based Multilingual Voice Assistant for Farmers 🌾")
