import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
from bs4 import BeautifulSoup
import pywhatkit
from dotenv import load_dotenv
import os
from utils import beep, thinking_animation, askAI, fetchNews

# Load .env
load_dotenv()
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

# Speech engine
engine = pyttsx3.init()

def speak(text):
    print(f"\nNanu: {text}")
    engine.say(text)
    engine.runAndWait()

# Process Commands
def processCommand(command):
    command = command.lower()

    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open whatsapp" in command:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif "news" in command:
        if "sports" in command:
            fetchNews("sports", speak)
        elif "tech" in command or "technology" in command:
            fetchNews("technology", speak)
        elif "business" in command:
            fetchNews("business", speak)
        elif "entertainment" in command:
            fetchNews("entertainment", speak)
        else:
            fetchNews("top", speak)

    elif command.startswith("play "):
        song = command.replace("play", "").strip()
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif "ask ai" in command or "question" in command:
        question = command.replace("ask ai", "").replace("question", "").strip()
        if question:
            speak("Let me think...")
            answer = askAI(question)
            speak(answer)
        else:
            speak("Please ask a complete question.")

    else:
        speak("Sorry, I didn’t understand that command.")

# Main Loop
if __name__ == "__main__":
    recognizer = sr.Recognizer()
    speak("Initializing Nanu...")

    while True:
        print("\n🎤 Say 'Nanu' to activate...")
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            try:
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
                word = recognizer.recognize_google(audio)
                print("Heard:", word)

                if word.lower() == "nanu":
                    beep()
                    speak("Yes, I'm listening...")

                    with sr.Microphone() as source2:
                        audio2 = recognizer.listen(source2)
                        command = recognizer.recognize_google(audio2)
                        print("Command:", command)
                        processCommand(command)

            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print("Error:", e)
