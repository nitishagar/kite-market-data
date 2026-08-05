"""Configuration loader for Kite Connect credentials.

Secrets are read ONLY from environment variables (optionally loaded from a
local, gitignored `.env` file). They are never hardcoded or committed.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv
    load_dotenv()  # loads .env if present; no-op otherwise
except ImportError:
    pass  # .env support is optional


@dataclass(frozen=True)
class KiteConfig:
    api_key: str
    api_secret: str
    access_token: str | None = None

    @classmethod
    def from_env(cls) -> "KiteConfig":
        api_key = os.environ.get("KITE_API_KEY")
        api_secret = os.environ.get("KITE_API_SECRET")
        if not api_key or not api_secret:
            raise RuntimeError(
                "KITE_API_KEY and KITE_API_SECRET must be set in the "
                "environment (or a local .env file). Copy .env.example -> .env."
            )
        return cls(
            api_key=api_key,
            api_secret=api_secret,
            access_token=os.environ.get("KITE_ACCESS_TOKEN"),
        )
