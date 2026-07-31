"""
brain.py
---------
Ye Jarvis ka 'dimaag' hai. Desktop version (jarvis_desktop.py) aur
web backend (app.py) — dono isi file ko use karte hain, taaki
logic ek hi jagah maintain karna pade.

Hybrid approach:
1. Pehle fixed rules check hote hain (fast, free, offline).
2. Agar koi rule match na ho, query Gemini API ko bhej di jaati hai
   aur uska jawab wapas diya jaata hai.

Gemini API use karne ke liye (FREE hai, koi credit card nahi chahiye):
    pip uninstall google-generativeai -y
    pip install google-genai
    API key yahan se lo (Google account se login): https://aistudio.google.com/apikey
    Environment variable set karo: GEMINI_API_KEY
    (Windows CMD:  set GEMINI_API_KEY=your_key_here)
    (Windows PowerShell:  $env:GEMINI_API_KEY="your_key_here")
    (Mac/Linux:  export GEMINI_API_KEY=your_key_here)
"""

import datetime
import os
import webbrowser

from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# --- Brave Browser Setup ---
brave_path = "C:/Program Files/BraveSoftware/Brave-Browser/Application/brave.exe"

if os.path.exists(brave_path):
    webbrowser.register('brave', None, webbrowser.BackgroundBrowser(brave_path))
    browser = webbrowser.get('brave')
else:
    browser = webbrowser  # Fallback agar Brave na mile

# Jarvis ka personality/behaviour Gemini ko yahan bataya jaata hai
SYSTEM_PROMPT = (
    "Tum Jarvis ho, ek helpful voice assistant. Hamesha short, clear "
    "aur friendly jawab do (2-3 sentences se zyada mat likho, kyunki "
    "ye jawab bola bhi jaayega). User Hindi/English mix (Hinglish) "
    "mein baat karta hai, tum bhi usi tarah reply karo."
)


def ask_gemini(query: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=query,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
            ),
        )
        return response.text
    except Exception as e:
        error_text = str(e)
        print(f"Gemini API error: {e}")
        if "429" in error_text or "quota" in error_text.lower():
            return "Oops! There's a minor glitch in my circuits. I'm working on fixing it right away."


def process_query(query: str) -> str:
    query = query.lower().strip()

    if "time" in query:
        now = datetime.datetime.now().strftime("%H:%M")
        return f"Abhi time hai {now}"

    elif "date" in query:
        today = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"Aaj ki date hai {today}"

    elif "your name" in query or "naam" in query:
        return "Mei ek chat bot hun Google ki API help se banaya gaya hu."

    elif "hello" in query or "hi" in query:
        return "Hello! Kaise madad kar sakta hoon?"

    elif "how are you" in query:
        return "Main theek hoon, aapka din kaisa ja raha hai?"

    # --- App / website kholne wale commands (Brave Browser) ---
    elif "open youtube" in query or "youtube kholo" in query:
        browser.open("https://www.youtube.com")
        return "YouTube khol raha hoon."

    elif "open whatsapp" in query or "whatsapp kholo" in query:
        browser.open("https://web.whatsapp.com")
        return "WhatsApp khol raha hoon."

    elif "open google" in query or "google kholo" in query:
        browser.open("https://www.google.com")
        return "Google khol raha hoon."

    elif "open gmail" in query or "gmail kholo" in query:
        browser.open("https://mail.google.com")
        return "Gmail khol raha hoon."

    elif "open instagram" in query or "instagram kholo" in query:
        browser.open("https://www.instagram.com")
        return "Instagram khol raha hoon."

    elif "open facebook" in query or "facebook kholo" in query:
        browser.open("https://www.facebook.com")
        return "Facebook khol raha hoon."
    else:
        # Fixed rule nahi mila, toh Gemini se pucho
        return ask_gemini(query)