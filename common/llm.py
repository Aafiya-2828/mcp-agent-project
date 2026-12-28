import os
import pathlib

from dotenv import load_dotenv
from openai import OpenAI

ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=5,  # waits and retries if you hit a rate limit
)

MODEL = "gemini-3.5-flash-lite"

def chat(messages, tools):
    reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tools)
    return reply.choices[0].message