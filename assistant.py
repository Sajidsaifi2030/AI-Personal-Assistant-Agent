from ai_brain import ask_ai
from voice_output import speak

from memory import (
    load_memory,
    add_message,
    clear_memory
)

from tools import (
    get_time,
    get_date,
    open_google,
    open_youtube,
    search_google,
    save_note,
    read_notes,
    show_help
)


def process_command(command, voice_mode=False):

    command = command.strip()
    lower = command.lower()

    if not command:
        return "Please say something."

    if lower in ["exit", "quit", "stop", "bye"]:
        return "Goodbye! Have a nice day."

    if lower in ["time", "what is the time", "current time"]:
        return "Current time is " + get_time()

    if lower in ["date", "today's date", "today date"]:
        return "Today's date is " + get_date()

    if lower in ["open google", "google kholo"]:
        return open_google()

    if lower in ["open youtube", "youtube kholo"]:
        return open_youtube()

    if lower.startswith("search "):
        query = command[7:].strip()

        if query:
            return search_google(query)

        return "Please enter a search query."

    if lower.startswith("save note "):
        note = command[10:].strip()

        if note:
            return save_note(note)

        return "Please tell me what to save."

    if lower in ["read notes", "show notes"]:
        return read_notes()

    if lower in ["help", "commands"]:
        return show_help()

    if lower == "clear memory":
        clear_memory()
        return "Conversation memory cleared."

    # AI response
    history = load_memory()

    answer = ask_ai(command, history)

    add_message("user", command)
    add_message("assistant", answer)

    return answer


def run_assistant(command, voice_mode=False):

    answer = process_command(command, voice_mode)

    if voice_mode:
        speak(answer)
    else:
        print("\nJarvis:", answer)

    return answer