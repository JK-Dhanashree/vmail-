import speech_recognition as sr

recognizer = sr.Recognizer()

print("🔊 Available Microphones:", sr.Microphone.list_microphone_names())  # List available mics

with sr.Microphone() as source:
    print("🎙️ Say something...")
    recognizer.adjust_for_ambient_noise(source)  # Adjust for background noise
    audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("✅ You said:", text)
    except sr.UnknownValueError:
        print("❌ Sorry, I couldn't understand.")
    except sr.RequestError:
        print("❌ Error connecting to Google API.")
