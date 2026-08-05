import os
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

# Get API key
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Send message to AI
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "user",
            "content": "Hello AI, introduce yourself"
        }
    ]
)

# Print AI answer
print(response.choices[0].message.content)