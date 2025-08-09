from flask import Flask, render_template, request, send_file
from googletrans import Translator
from gtts import gTTS
import os
import speech_recognition as sr

app = Flask(__name__)
translator = Translator()

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'static'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ---------- Routes ----------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/asr', methods=['POST'])
def asr():
    lang_code = request.form['asr_lang']
    file = request.files['asr_audio']
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        recognizer = sr.Recognizer()
        with sr.AudioFile(filepath) as source:
            audio_data = recognizer.record(source)
            try:
                text = recognizer.recognize_google(audio_data, language=lang_code)
            except:
                text = "Sorry, could not recognize the speech."

        return render_template('index.html', asr_result=text)

@app.route('/tts', methods=['POST'])
def tts():
    lang_code = request.form['tts_lang']
    file = request.files['tts_file']
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()

        speech = gTTS(text, lang=lang_code)
        output_path = os.path.join(OUTPUT_FOLDER, 'output.mp3')
        speech.save(output_path)

        return render_template('index.html', tts_audio=output_path)

@app.route('/t2t', methods=['POST'])
def t2t():
    input_text = request.form['t2t_text']
    from_lang = request.form['from_lang']
    to_lang = request.form['to_lang']

    try:
        translated = translator.translate(input_text, src=from_lang, dest=to_lang)
        translated_text = translated.text
    except:
        translated_text = "Translation error."

    return render_template('index.html', t2t_result=translated_text)

if __name__ == '__main__':
    app.run(debug=True)
