# JARVIS - Desktop Assistant using Python

import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except Exception:
        print("Sorry, I did not understand.")
        return ""

def wish_user():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good Morning")

    elif hour < 18:
        speak("Good Afternoon")

    else:
        speak("Good Evening")

    speak("I am jarvis. How can I help you?")

# Main Program
wish_user()

while True:
    command = take_command()

    # Open Google
    if "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    # Open YouTube
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    # Tell me the time
    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {time}")

    # Open Notepad
    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")

    # Exit Program
    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        break