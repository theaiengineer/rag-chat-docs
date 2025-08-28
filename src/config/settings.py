from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv

@dataclass
class Settings:
    api_key: str
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.2
    max_tokens: int = 512

def load_settings() -> Settings:
    load_dotenv()
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise SystemExit("Missing OPENAI_API_KEY (set it in .env).")
    return Settings(
        api_key=key,
        model_name=os.environ.get("MODEL_NAME", "gpt-4o-mini"),
        temperature=float(os.environ.get("TEMPERATURE", "0.2")),
        max_tokens=int(os.environ.get("MAX_TOKENS", "512")),
    )
