"""Création et démarrage du bot."""

import logging
import pkgutil

import discord
from discord.ext import commands

from bot import cogs
from bot.config import Settings, load_settings

log = logging.getLogger("collabot")


class CollaBot(commands.Bot):
    def __init__(self, settings: Settings) -> None:
        intents = discord.Intents.default()
        intents.members = True
        super().__init__(command_prefix=commands.when_mentioned, intents=intents)
        self.settings = settings

    async def setup_hook(self) -> None:
        # Charge automatiquement chaque module de bot/cogs/
        for module in pkgutil.iter_modules(cogs.__path__):
            await self.load_extension(f"{cogs.__name__}.{module.name}")
            log.info("Cog chargé : %s", module.name)

        if self.settings.guild_id:
            # Dev : synchronisation instantanée sur un serveur de test
            guild = discord.Object(id=self.settings.guild_id)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
        else:
            await self.tree.sync()

    async def on_ready(self) -> None:
        log.info("Connecté en tant que %s", self.user)


def run() -> None:
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s"
    )
    settings = load_settings()
    CollaBot(settings).run(settings.token, log_handler=None)
