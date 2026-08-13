import os

from dotenv import load_dotenv
load_dotenv()

def get_openrouter_api_key()->str:
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is not set")
    return api_key

def get_openrouter_url()->str:
    url = os.getenv("OPENROUTER_URL")

    if not url:
        raise ValueError("OPENROUTER_URL is not set")
    return url

def get_openrouter_model()->str:
    model = os.getenv("OPENROUTER_MODEL")

    if not model:
        raise ValueError("OPENROUTER_MODEL is not set")
    return model
