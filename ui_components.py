import discord

from config import VOUCH_TITLE_URL, FOOTER_TEXT


async def resolve_member(guild, raw):
    raw = raw.strip()

    if raw.startswith("<@") and raw.endswith(">"):
        raw = raw.replace("<@", "").replace("!", "").replace(">", "")

    if raw.isdigit():
        uid = int(raw)
        return guild.get_member(uid) or await guild.fetch_member(uid)

    for m in guild.members:
        if m.name == raw or m.display_name == raw:
            return m

    return None


def build_vouch_embed(guild, vouch_no, vouched_by, vouched_for, vouch_text, vouched_at):
    """Classic Embed-style vouch post (legacy/fallback style)."""
    embed = discord.Embed(
        title="Thx for da vch <3",
        url=VOUCH_TITLE_URL if VOUCH_TITLE_URL else None,
        color=discord.Color.from_rgb(47, 49, 54),
        description="⭐" * 5,
    )

    embed.add_field(name="**Vouch:**", value=vouch_text, inline=False)

    embed.add_field(
        name="**Vouch for:**",
        value=f"{vouched_for.mention} (`{vouched_for.id}`)",
        inline=False,
    )

    embed.add_field(name="**Vouch Nº:**", value=str(vouch_no), inline=True)
    embed.add_field(name="**Vouched by:**", value=vouched_by.mention, inline=True)
    embed.add_field(name="**Vouched at:**", value=vouched_at, inline=True)

    embed.set_footer(
        text=FOOTER_TEXT,
        icon_url=guild.icon.url if guild.icon else None,
    )

    return embed


class VouchLayout(discord.ui.LayoutView):
    """
    Components V2 vouch layout.

    Renders the vouch as a Container with TextDisplay components instead of
    a classic Embed. Sent with the IS_COMPONENTS_V2 flag (handled
    automatically by discord.py when a LayoutView is passed to `send`).
    """

    def __init__(self, guild, vouch_no, vouched_by, vouched_for, vouch_text, vouched_at):
        super().__init__(timeout=None)

        title_line = "## Thx for da vch <3"
        if VOUCH_TITLE_URL:
            title_line = f"## [Thx for da vch <3]({VOUCH_TITLE_URL})"

        body = (
            f"{title_line}\n"
            f"{'⭐' * 5}\n"
            f"\n"
            f"**Vouch:**\n{vouch_text}\n"
            f"\n"
            f"**Vouch for:** {vouched_for.mention} (`{vouched_for.id}`)\n"
        )

        meta = (
            f"**Vouch Nº:** {vouch_no}\n"
            f"**Vouched by:** {vouched_by.mention}\n"
            f"**Vouched at:** {vouched_at}"
        )

        footer = f"-# {FOOTER_TEXT}"

        container = discord.ui.Container(
            discord.ui.TextDisplay(body),
            discord.ui.Separator(),
            discord.ui.TextDisplay(meta),
            discord.ui.Separator(),
            discord.ui.TextDisplay(footer),
            accent_color=discord.Color.from_rgb(47, 49, 54),
        )

        self.add_item(container)
