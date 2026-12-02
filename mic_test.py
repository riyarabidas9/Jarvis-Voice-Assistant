
import speech_recognition as sr

print("JARVIS MICROPHONE TEST STARTED")

recognizer = sr.Recognizer()

print("\nAvailable microphones:")

try:
    microphones = sr.Microphone.list_microphone_names()

    for index, name in enumerate(microphones):
        print(f"{index}: {name}")

    print("\nOpening microphone...")

    with sr.Microphone() as source:
        print("Adjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        print("\nSpeak now! You have 5 seconds.")
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=8
        )

    print("\nProcessing your voice...")

    result = recognizer.recognize_google(
        audio,
        language="en-IN"
    )

    print("You said:", result)

except sr.WaitTimeoutError:
    print("No speech detected. Try again.")

except sr.UnknownValueError:
    print("Sorry, I could not understand your voice.")

except sr.RequestError as e:
    print("Internet or recognition service error:", e)

except Exception as e:
    print("Microphone error:", e)

print("\nMICROPHONE TEST FINISHED")

