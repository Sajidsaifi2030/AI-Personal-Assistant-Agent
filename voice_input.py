import speech_recognition as sr

def listen():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("\nListening...")
            recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )

            audio = recognizer.listen(
                source, timeout=5, phrase_time_limit=15
            )

        text = recognizer.recognize_google(
            audio, language="en-IN"
        )

        print("You:", text)

        return text

    except sr.WaitTimeoutError:
        print("No voice detected.")
        return""

    except sr.UnknownValueError:
        print("Voice samajh nahi aayi.")
        return""

    except Exception as error:
        print("Microphone Error:", error)
        return""