"""
Chatbot_desktop.py
-------------------
Desktop version — mic se sunta hai, speaker se bolta hai.
Run: python Chatbot_desktop.py
"""

import pyttsx3 as pyt
import speech_recognition as sr
from brain import process_query

engine = pyt.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    engine.say(audio)
    print(f"Chatbot: {audio}")
    engine.runAndWait()


def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening........")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en')
        print(f"User said: {query}")
    except Exception:
        print("Say that again please, sir")
        return "none"
    return query


if __name__ == "__main__":
    speak("Hello, Rahul!")
    while True:
        query = takecommand()
        if query == "none":
            continue
        if "exit" in query.lower() or "bye" in query.lower():
            speak("Bye Bhai!")
            break

        response = process_query(query)
        speak(response)
