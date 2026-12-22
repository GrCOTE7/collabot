"""Commandes générales."""

from discord import Interaction, app_commands
from discord.ext import commands


class General(commands.Cog):
    @app_commands.command(name="pong", description="Répond ping")
    async def pong(self, interaction: Interaction) -> None:
        await interaction.response.send_message("ping")

    @app_commands.command(name="hi", description="Répond Salut !")
    async def hi(self, interaction: Interaction) -> None:
        await interaction.response.send_message("Salut !")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(General())
