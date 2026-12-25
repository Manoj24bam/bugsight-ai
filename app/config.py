import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

NEBIUS_API_KEY = os.getenv("NEBIUS_API_KEY", "")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")
COMPOSIO_API_KEY = os.getenv("COMPOSIO_API_KEY", "")

NEBIUS_BASE_URL = "https://api.tokenfactory.nebius.com/v1/"
NEMOTRON_MODEL = "nvidia/Nemotron-3.5-Super-VL"


def get_nebius_client() -> OpenAI:
    if not NEBIUS_API_KEY:
        raise ValueError("NEBIUS_API_KEY is missing in your .env file.")
    return OpenAI(base_url=NEBIUS_BASE_URL, api_key=NEBIUS_API_KEY)
