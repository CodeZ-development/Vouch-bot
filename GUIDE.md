# Guide — NxVouchBot

Made by **Void & CodeX dev** — [discord.gg/codez](https://discord.gg/codez)

This goes a bit deeper than the README — how things fit together, common gotchas, and how to tweak the bot for your server.

## How a vouch flows through the bot

1. Someone runs `+rep @user some text` in the allowed channel.
2. `prefix_commands.py` resolves the target (mention / raw ID / username) via `resolve_member()` in `ui_components.py`.
3. `storage.py` bumps the vouch counter and writes a row into `vouches.db`.
4. Depending on `USE_COMPONENTS_V2`, either:
   - a `VouchLayout` (Components V2 `Container` + `TextDisplay`) is built and sent, or
   - a classic `discord.Embed` is built and sent.
5. The bot reacts to its own post with `VOUCH_REACTION`.
6. A short-lived "✅ Vouch posted." confirmation appears and deletes itself.

## Why Components V2?

Discord's newer message components (`Container`, `TextDisplay`, `Section`, `Separator`, etc.) let you build a message that looks more like a custom card than a stock embed — no mandatory side color bar, more control over spacing and layout. `ui_components.py` has a `VouchLayout` class that builds this using `discord.ui.LayoutView`.

If you're on an older `discord.py` version that predates this, set:
```
USE_COMPONENTS_V2=false
```
in `.env` and the bot will use the original embed layout instead. Both code paths are kept side-by-side in `ui_components.py` so you can switch anytime without losing functionality.

## Customizing the vouch card

Open `ui_components.py` and look at `VouchLayout.__init__`. The `body` and `meta` strings control what's shown — they support Discord markdown (`##` headers, `**bold**`, etc.) since `TextDisplay` renders markdown same as normal message content.

For the classic embed path, edit `build_vouch_embed()` in the same file — it's a normal `discord.Embed` with `add_field()` calls.

## Adding more prefix commands

`prefix_commands.py` is a Cog (`PrefixCommands`). To add another text command, add a method inside that class decorated with `@commands.command(name="yourcommand")`, following the same pattern as `rep`. It'll be loaded automatically since `codez.py` calls `bot.load_extension("prefix_commands")` in `setup_hook`.

## Common issues

**Slash command doesn't show up / takes forever to appear**
Set `GUILD_ID` in `.env` to your server's ID. Without it, slash commands sync globally, which can take up to an hour to propagate.

**"Vouch channel not found"**
Double check `VOUCH_CHANNEL_ID` is the channel's numeric ID (right-click the channel → Copy Channel ID; you need Developer Mode on in Discord settings to see this option), and that the bot actually has access to that channel.

**`+rep` does nothing at all**
- Confirm `Message Content Intent` is turned on for your bot in the Discord Developer Portal — without it, the bot can't read command text.
- If `COMMAND_CHANNEL_ID` is set, the command only works in that one channel.

**Components V2 message fails to send / errors about `LayoutView`**
Your `discord.py` install is likely too old. Run `pip install -U discord.py` to update, or set `USE_COMPONENTS_V2=false` as a workaround.

**Vouch numbers seem off after testing**
Use `/reset_vouches start_from:1` (or any number) to reset the counter at any time. This only resets the counter file — it does not delete rows from `vouches.db`.

## Resetting everything for a fresh start

If you want a completely clean slate (e.g. before launching on a new server):
1. Stop the bot.
2. Delete `vouches.db` and `vouch_counter.json`.
3. Restart the bot — both files regenerate automatically on first run.

## Getting help

Stuck on something not covered here? Drop into [discord.gg/codez](https://discord.gg/codez) and ask.
