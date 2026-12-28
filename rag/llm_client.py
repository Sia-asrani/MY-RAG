import os

from dotenv import load_dotenv
from groq import Groq
from config import LLM_MODEL, TEMPERATURE


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(prompt):

    response = client.chat.completions.create(

        model=LLM_MODEL,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=TEMPERATURE
    )

    return response.choices[0].message.content
