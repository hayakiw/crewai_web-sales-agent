import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
SERPER_API_KEY = os.getenv("SERPER_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini/gemini-2.5-flash")
