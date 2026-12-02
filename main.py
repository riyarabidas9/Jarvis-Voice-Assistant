
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()
engine.setProperty("rate", 175)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(
            audio, language="en-IN"
        )
        print("YOU:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""

def run_jarvis():
    speak("Hello! I am Jarvis. How can I help you?")

    while True:
        command = listen()

        if "jarvis" in command:
            command = command.replace("jarvis", "").strip()

        if "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        elif "date" in command:
            today = datetime.date.today().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "stop" in command or "exit" in command:
            speak("Goodbye!")
            break

        elif command:
            speak("I do not know that command yet.")

if __name__ == "__main__":
    run_jarvis()

