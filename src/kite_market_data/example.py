"""Minimal example: build a Kite Connect session from env-loaded credentials.

Install deps first:  pip install kiteconnect python-dotenv
Then:               cp .env.example .env  # and fill in real values
"""
from __future__ import annotations

from .config import KiteConfig


def main() -> None:
    cfg = KiteConfig.from_env()  # raises if secrets are missing

    # Imported lazily so the module is usable without the SDK installed.
    from kiteconnect import KiteConnect

    kite = KiteConnect(api_key=cfg.api_key)
    if cfg.access_token:
        kite.set_access_token(cfg.access_token)

    # Example data access: instruments master
    instruments = kite.instruments()
    print(f"Loaded {len(instruments)} instruments")


if __name__ == "__main__":
    main()
