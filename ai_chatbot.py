import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

with open("quotes.json", "r", encoding="utf-8") as file:
    quotes = json.load(file)

knowledge = ""

for item in quotes:
    knowledge += f"""
Quote: {item['quote']}
Author: {item['author']}

"""


def ask_ai(question: str):

    prompt = f"""
You are a chatbot that answers questions using only the information below.

Quotes database:

{knowledge}

User question:
{question}

Answer clearly.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content