"""Shared setup for every lab: read the key from .env and make the chat model."""

import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # copies OPENAI_API_KEY (and CHAT_MODEL, if you set one) from .env into the environment

MODEL_NAME = os.getenv("CHAT_MODEL", "openai:gpt-5.6-luna")  # the same default as the real AgriVibe


def make_model():
    """Makes the chat model every lab uses. Nothing is sent to OpenAI until you call it."""
    return init_chat_model(MODEL_NAME, use_responses_api=True)
