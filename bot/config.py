"""Configuration chargée depuis les variables d'environnement (.env)."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    token: str
    guild_id: int | None


def load_settings() -> Settings:
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        raise SystemExit("DISCORD_TOKEN manquant : renseigne-le dans le fichier .env")
    guild = os.getenv("DISCORD_GUILD_ID", "").strip()
    return Settings(token=token, guild_id=int(guild) if guild else None)
