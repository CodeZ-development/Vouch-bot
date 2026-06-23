"""
Prefix commands for the vouch bot.

Split out from the main entry file so the +rep logic (and any future
prefix commands) can be maintained independently of bot setup/wiring.
"""

from datetime import datetime

import discord
from discord.ext import commands

from config import (
    COMMAND_CHANNEL_ID,
    VOUCH_CHANNEL_ID,
    VOUCH_REACTION,
    AUTO_DELETE_SECONDS,
    USE_COMPONENTS_V2,
)
from storage import get_next_vouch_no, insert_vouch
from ui_components import resolve_member, build_vouch_embed, VouchLayout


async def safe_reply(ctx, content, seconds=None):
    try:
        msg = await ctx.reply(content, mention_author=False)
        await msg.delete(delay=seconds or AUTO_DELETE_SECONDS)
    except Exception:
        pass


class PrefixCommands(commands.Cog):
    """Cog housing the +rep prefix command."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="rep")
    async def rep(self, ctx: commands.Context, user: str = None, *, vouch_text: str = None):
        if not ctx.guild:
            return

        if COMMAND_CHANNEL_ID and ctx.channel.id != COMMAND_CHANNEL_ID:
            await safe_reply(ctx, f"Use this command in <#{COMMAND_CHANNEL_ID}> only.")
            return

        if not user or not vouch_text:
            await safe_reply(ctx, f"Usage: `{ctx.prefix}rep <@user|id|name> <text>`", 8)
            return

        target = await resolve_member(ctx.guild, user)
        if not target:
            await safe_reply(ctx, "User not found.", 8)
            return

        vouch_channel = ctx.guild.get_channel(VOUCH_CHANNEL_ID)
        if not vouch_channel:
            await safe_reply(ctx, "Vouch channel not found.", 8)
            return

        vouch_no = get_next_vouch_no()
        vouched_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        insert_vouch(
            ctx.guild.id,
            vouch_no,
            ctx.author.id,
            target.id,
            vouch_text,
            vouched_at,
        )

        if USE_COMPONENTS_V2:
            layout = VouchLayout(
                ctx.guild, vouch_no, ctx.author, target, vouch_text, vouched_at
            )
            msg = await vouch_channel.send(view=layout)
        else:
            embed = build_vouch_embed(
                ctx.guild, vouch_no, ctx.author, target, vouch_text, vouched_at
            )
            msg = await vouch_channel.send(embed=embed)

        try:
            await msg.add_reaction(VOUCH_REACTION)
        except Exception:
            pass

        try:
            confirm = await ctx.send("✅ Vouch posted.")
            await confirm.delete(delay=AUTO_DELETE_SECONDS)
        except Exception:
            pass


async def setup(bot: commands.Bot):
    await bot.add_cog(PrefixCommands(bot))
