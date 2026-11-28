import json
import os

DATA_FOLDER = "data"
MEMORY_FILE = os.path.join(
    DATA_FOLDER, "memory.json"
)

os.makedirs(DATA_FOLDER, exist_ok=True)


def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_memory(history):

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            history,
            file,
            indent=4,
            ensure_ascii=False
        )


def add_message(role, message):

    history = load_memory()

    history.append({
        "role": role,
        "content": message
    })

    # Last 30 messages retain karna
    history = history[-30:]

    save_memory(history)


def clear_memory():

    save_memory([])