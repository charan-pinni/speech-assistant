# 🌍 Speech and Text Translator

A Flask-based web application that provides multilingual language processing capabilities, including:

- 🎤 Speech-to-Text (ASR)
- 🔊 Text-to-Speech (TTS)
- 🌐 Text-to-Text Translation

The application leverages Google Speech Recognition, Google Translate, and Google Text-to-Speech APIs to deliver an intuitive interface for speech recognition, translation, and speech synthesis.

---

## 🚀 Features

### 🎤 Automatic Speech Recognition (ASR)
- Upload an audio file (.wav)
- Convert speech into text
- Supports multiple languages

### 🔊 Text-to-Speech (TTS)
- Upload a text file
- Convert text into natural speech
- Download or play the generated MP3

### 🌐 Text Translation
- Translate text between multiple languages
- Supports source and destination language selection

---

## 🛠️ Tech Stack

- Python
- Flask
- Google Speech Recognition
- Google Translate API (googletrans)
- Google Text-to-Speech (gTTS)
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```
speech-assistant/
│
├── static/
│   └── output.mp3
│
├── templates/
│   └── index.html
│
├── uploads/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 📦 Installation

### Clone the repository

```bash
git clone https://github.com/charan-pinni/speech-assistant.git
```

### Navigate to the project

```bash
cd speech-assistant
```

### Create a virtual environment

Windows

```bash
python -m venv anith
```

Activate the virtual environment

```bash
anith\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

The application will start at

```
http://127.0.0.1:5000/
```

Open the URL in your browser.

---

## 📖 Usage

### Speech-to-Text

1. Select the speech recognition language.
2. Upload a WAV audio file.
3. Click **Convert**.
4. View the recognized text.

### Text-to-Speech

1. Select the output language.
2. Upload a text (.txt) file.
3. Click **Generate Speech**.
4. Listen to the generated MP3.

### Text Translation

1. Enter the input text.
2. Select source language.
3. Select destination language.
4. Click **Translate**.
5. View the translated text.

---

## 📋 Requirements

- Python 3.11 or Python 3.12 (Recommended)
- Flask
- googletrans==4.0.0rc1
- gTTS
- SpeechRecognition

> **Note:** `googletrans==4.0.0rc1` is currently incompatible with Python 3.13+ because it depends on the removed `cgi` module. Use Python 3.11 or 3.12 for this project.

---

## 📸 Screenshots

Add screenshots of:

- Home Page
- Speech-to-Text
- Text-to-Speech
- Text Translation

---

## 🔮 Future Enhancements

- Live microphone speech recognition
- Drag-and-drop file upload
- Support for additional audio formats
- Download translated text
- User authentication
- Translation history
- Responsive mobile interface

---

## 👨‍💻 Author

**Charan Pinniboyina**

- GitHub: https://github.com/charan-pinni
- LinkedIn: https://www.linkedin.com/in/charanpinni/

---

## 📄 License

This project is developed for educational and learning purposes.
