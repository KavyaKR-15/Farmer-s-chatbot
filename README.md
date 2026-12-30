# 🌾 Farmer's Chatbot

An AI-powered multilingual chatbot designed to help farmers get information and assistance through **voice and text interaction**. The application uses speech recognition, translation, Generative AI, and text-to-speech to make agricultural information more accessible.

## 🚀 Live Demo

🔗 **Live Application:** [Open the website](https://farmer-s-chatbot.streamlit.app/)

<img width="1917" height="868" alt="image" src="https://github.com/user-attachments/assets/59905c53-4dec-4451-9ddb-6e7ad4d9dd23" />

## 🎥 How It Works

The chatbot follows this pipeline:

**🎤 Speech Input → 📝 Speech-to-Text → 🌐 Translation → 🤖 Groq AI → 🌐 Translation → 🔊 Text-to-Speech**

Users can communicate with the chatbot in multiple Indian languages and receive AI-generated responses.

## 🌍 Supported Languages

* 🇬🇧 English
* 🇮🇳 Hindi
* 🇮🇳 Tamil
* 🇮🇳 Telugu
* 🇮🇳 Kannada

## ✨ Features

* 🎤 Voice-based interaction
* 💬 Text-based chatbot
* 🌐 Multilingual support
* 🤖 AI-powered responses using Groq
* 🔊 Text-to-speech responses
* 🌾 Farmer-friendly interface
* ⚡ Fast AI responses
* 📱 Simple and accessible web interface

## 🛠️ Technologies Used

| Technology        | Purpose                         |
| ----------------- | ------------------------------- |
| Python            | Core programming                |
| Streamlit         | Web application                 |
| Groq              | Generative AI                   |
| SpeechRecognition | Speech-to-text                  |
| Deep Translator   | Language translation            |
| gTTS              | Text-to-speech                  |
| python-dotenv     | Environment variable management |

## 📂 Project Structure

```text
Farmer-s-chatbot/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── ...
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/KavyaKR-15/Farmer-s-chatbot.git
cd Farmer-s-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY="your_groq_api_key"
```

**Never upload your `.env` file to GitHub.**

Make sure `.gitignore` contains:

```text
.env
venv/
__pycache__/
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## ☁️ Deployment

The application can be deployed using **Streamlit Community Cloud**.

After deployment, add your API key under:

**Streamlit Cloud → App Settings → Secrets**

Use TOML format:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

## 🔐 Security

API keys and other sensitive credentials should never be committed to GitHub.

Use environment variables locally and Streamlit Secrets when deploying.

## 🎯 Objective

The main objective of Farmer's Chatbot is to provide farmers with an **easy-to-use multilingual AI assistant** that reduces language barriers and enables natural voice-based interaction.

## 🔮 Future Enhancements

* 📷 Crop disease detection using images
* 🌦️ Real-time weather information
* 💰 Crop price and market information
* 🌱 Personalized crop recommendations
* 🗣️ Support for additional Indian languages
* 📱 Mobile application
* 📍 Location-based agricultural recommendations

## 👩‍💻 Author

**Kavya K R**

B.E. Computer Science and Engineering

---

⭐ If you find this project useful, consider giving the repository a star!
