from openai import OpenAI
from config import API_KEY, MODEL

client = OpenAI(api_key=API_KEY)

def ask_ai(question, history=None):

    if history is None:
        history = []

    try:
        response = client.responses.create(
            model=MODEL,
            instructions="""
            You are Jarvis, a smart personal AI assistant.
            Answer in simple Hindi or English according to the user's language.
            Be friendly, helpful and accurate.
            Keep answers easy to understand.
            """,
            input=history+[
                {"role":"user","content":question}
            ]
        )

        return response.output_text
    except Exception as error:
        return f" AI Error: {error}"