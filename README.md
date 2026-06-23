# NxVouchBot

A lightweight Discord bot for tracking community vouches/reputation. Members use `+rep` to vouch for someone, the bot logs it, numbers it, and posts a clean confirmation in your vouch channel.

Made by **Void & CodeX dev** — [discord.gg/codez](https://discord.gg/codez)

---

## Features

- `+rep @user <text>` — post a vouch for someone
- Auto-incrementing vouch numbers, stored in `vouch_counter.json`
- Full history saved to a local SQLite database (`vouches.db`)
- Vouch posts rendered with **Discord Components V2** (the new `Container` / `TextDisplay` layout) for a cleaner look than a classic embed — falls back to a regular embed if you turn it off
- `/reset_vouches` slash command (Manage Server permission required) to reset the counter
- Optional channel lock so `+rep` only works where you want it
- Self-cleaning command replies (auto-delete after a few seconds, configurable)

## Requirements

- Python 3.10+
- A Discord bot application + token ([discord.com/developers](https://discord.com/developers/applications))
- `Message Content` and `Server Members` intents enabled for your bot in the Developer Portal

## Setup

1. Clone/download this folder.
2. Install dependencies:
   ```bash
   pip install -U discord.py python-dotenv
   ```
3. Copy `.env.example` to `.env` and fill in your values:
   ```bash
   cp .env.example .env
   ```
4. Edit `.env`:
   | Variable | What it does |
   |---|---|
   | `BOT_TOKEN` | Your bot's token |
   | `PREFIX` | Prefix for text commands (default `+`) |
   | `VOUCH_CHANNEL_ID` | Channel ID where vouches get posted |
   | `COMMAND_CHANNEL_ID` | (Optional) restrict `+rep` to one channel |
   | `VOUCH_TITLE_URL` | (Optional) link the vouch title to a URL |
   | `FOOTER_TEXT` | Footer text on the vouch post |
   | `GUILD_ID` | Your server ID, for instant slash command sync |
   | `AUTO_DELETE_SECONDS` | How long command replies stick around before deleting |
   | `VOUCH_REACTION` | Emoji reaction added to each vouch post |
   | `USE_COMPONENTS_V2` | `true`/`false` — Components V2 layout vs classic embed |
5. Run it:
   ```bash
   python codez.py
   ```

## Usage

```
+rep @someone They delivered fast and exactly as described, 10/10
```

This will:
1. Resolve `@someone` (mention, raw ID, or username all work)
2. Assign the next vouch number
3. Save it to the database
4. Post it in your vouch channel
5. React with the configured emoji
6. Send a quick "✅ Vouch posted." confirmation that deletes itself

To reset the counter (e.g. start a new season at #1):
```
/reset_vouches start_from:1
```

## File structure

```
codez.py            entry point — bot setup, slash commands, error handling
config.py           loads and exposes all .env settings
storage.py           SQLite + vouch counter logic
ui_components.py     member resolution + embed/Components V2 builders
prefix_commands.py   the +rep command (cog)
.env.example         template for your config
vouches.db           created on first run
vouch_counter.json   created on first run
```

## Notes

- If `VOUCH_CHANNEL_ID` or `COMMAND_CHANNEL_ID` isn't set correctly, the bot will tell the user instead of failing silently.
- Components V2 requires a reasonably recent `discord.py` version. If you're on an older install and posts error out, either upgrade (`pip install -U discord.py`) or set `USE_COMPONENTS_V2=false` to use the classic embed style.
- Treat your `.env` like a password — never share or commit it. If a token ever leaks, regenerate it immediately in the Developer Portal.

## Support

Questions, bugs, or feature requests — join [discord.gg/codez](https://discord.gg/codez).
