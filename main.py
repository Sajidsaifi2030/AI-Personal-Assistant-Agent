from assistant import run_assistant
from voice_input import listen
from voice_output import speak

from config import ASSISTANT_NAME


def main():

    print("=" * 45)
    print(f"     WELCOME TO {ASSISTANT_NAME.upper()}")
    print("       AI PERSONAL ASSISTANT")
    print("=" * 45)

    print("\nChoose Assistant Mode:")
    print("1. Text Mode")
    print("2. Voice Mode")
    print("3. Exit")

    while True:

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            print("\nText Assistant Started!")
            print("Type 'exit' to close.\n")

            while True:

                command = input("You: ").strip()

                if command.lower() in [
                    "exit", "quit", "bye", "stop"
                ]:
                    print("Jarvis: Goodbye!")
                    return

                run_assistant(command)

        elif choice == "2":

            print("\nVoice Assistant Started!")
            speak(f"Hello! I am {ASSISTANT_NAME}.")

            while True:

                command = listen()

                if not command:
                    continue

                if command.lower() in [
                    "exit", "quit", "bye", "stop"
                ]:
                    speak("Goodbye! Have a nice day.")
                    return

                run_assistant(command, voice_mode=True)

        elif choice == "3":

            print("Assistant Closed.")
            break

        else:

            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()