"""Gestion des messages de bienvenue"""

import logging

import discord
from discord.ext import commands

log = logging.getLogger(__name__)


class Welcome(commands.Cog):
    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        channel = discord.utils.get(member.guild.text_channels, name="bienvenue")

        if channel:
            await channel.send(
                f"Bienvenue {member.mention} sur le serveur Collabot (Dixit MrLeMalBot) !"
            )
        else:
            log.warning("Aucun channel 'bienvenue' trouvé sur %s", member.guild.name)

    @property
    def cog_name(self) -> str:
        return "Welcome"


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Welcome())
