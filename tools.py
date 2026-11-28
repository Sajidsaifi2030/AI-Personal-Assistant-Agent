import webbrowser
from datetime import datetime
from urllib.parse import quote
import os

from memory import load_memory


def get_time():

    return datetime.now().strftime("%I:%M %p")


def get_date():

    return datetime.now().strftime("%d-%m-%Y")


def open_google():

    webbrowser.open("https://www.google.com")
    return "Google opened successfully."


def open_youtube():

    webbrowser.open("https://www.youtube.com")
    return "YouTube opened successfully."


def search_google(query):

    url = "https://www.google.com/search?q=" + quote(query)

    webbrowser.open(url)

    return "Google search opened for " + query


def save_note(note):

    os.makedirs("data", exist_ok=True)

    with open(
        "data/notes.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write(note + "\n")

    return "Your note has been saved."


def read_notes():

    try:
        with open(
            "data/notes.txt",
            "r",
            encoding="utf-8"
        ) as file:

            return file.read() or "No notes available."

    except FileNotFoundError:
        return "No notes found."


def show_help():

    return """
    Available Commands:

    1. Time
    2. Date
    3. Open Google
    4. Open YouTube
    5. Search Google
    6. Save note: remember my meeting
    7. Read notes
    8. Exit
    """