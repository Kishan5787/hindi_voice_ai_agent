import speech_recognition as sr
from gtts import gTTS
import playsound
import os

from agent import agent_process
from memory import Memory

memory = Memory()

def speak_hindi(text):
    print("AI:", text)
    tts = gTTS(text=text, lang="hi")
    filename = "voice.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

def listen_hindi():
    r = sr.Recognizer()
    r.pause_threshold = 0.8

    with sr.Microphone() as source:
        print("🎤 बोलिए...")
        audio = r.listen(source, timeout=5, phrase_time_limit=5)

    try:
        return r.recognize_google(audio, language="hi-IN")
    except sr.WaitTimeoutError:
        return ""
    except sr.UnknownValueError:
        return ""

if __name__ == "__main__":
    speak_hindi("नमस्ते, मैं आपकी सरकारी योजना सहायक हूँ")

    while True:   # 🔁 LOOP START
        user_text = listen_hindi()
        print("User:", user_text)

        # Manual exit
        if "बंद" in user_text or "exit" in user_text:
            speak_hindi("धन्यवाद")
            break

        response = agent_process(user_text, memory)
        speak_hindi(response)

        # 🛑 Agent-driven stop
        if memory.get("stop"):
            break
