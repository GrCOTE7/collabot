"""Gestion des messages de bienvenue """
import discord
from discord.ext import commands


class Welcome(commands.Cog):
    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        channel = discord.utils.get(member.guild.text_channels, name="bienvenue")

        if channel:
            await channel.send(f"Bienvenue {member.mention} sur le serveur Collabot !")

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Welcome())
