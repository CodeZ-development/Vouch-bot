"""
codez.py — NxVouchBot entry point

Made by Void & CodeX dev (discord.gg/codez)
"""

import traceback

import discord
from discord.ext import commands
from discord import app_commands

from config import BOT_TOKEN, PREFIX, GUILD_ID
from storage import db_init, reset_counter
from prefix_commands import safe_reply

# -------------------------
# Bot Setup
# -------------------------
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)


# -------------------------
# Slash Sync
# -------------------------
@bot.event
async def setup_hook():
    db_init()

    await bot.load_extension("prefix_commands")

    if GUILD_ID:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        print("Slash commands synced to guild")
    else:
        await bot.tree.sync()
        print("Global slash commands synced")


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


# -------------------------
# /reset_vouches
# -------------------------
@bot.tree.command(name="reset_vouches", description="Reset vouch counter")
@app_commands.checks.has_permissions(manage_guild=True)
async def reset_vouches(interaction: discord.Interaction, start_from: int = 1):
    reset_counter(start_from)

    await interaction.response.send_message(
        f"✅ Counter reset. Next vouch will be **{start_from}**.",
        ephemeral=True,
    )


# -------------------------
# Error Handler
# -------------------------
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return

    print("Command error:", error)
    traceback.print_exc()
    await safe_reply(ctx, "❌ Error occurred.", 6)


if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN missing")

bot.run(BOT_TOKEN)
