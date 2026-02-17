from google import genai
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()
def gemini_api_key():
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        raise ValueError("GEMINI_API_KEY environment variable not set")
    return genai.Client(api_key=gemini_key)