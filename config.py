import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
PREFIX = os.getenv("PREFIX", "+")
VOUCH_CHANNEL_ID = int(os.getenv("VOUCH_CHANNEL_ID", "0"))
COMMAND_CHANNEL_ID = int(os.getenv("COMMAND_CHANNEL_ID", "0"))
VOUCH_TITLE_URL = os.getenv("VOUCH_TITLE_URL", "")
FOOTER_TEXT = os.getenv("FOOTER_TEXT", "Vouch Bot")

GUILD_ID = int(os.getenv("GUILD_ID", "0"))
AUTO_DELETE_SECONDS = int(os.getenv("AUTO_DELETE_SECONDS", "5"))

VOUCH_REACTION = os.getenv("VOUCH_REACTION", "✅")

# Toggle Discord Components V2 layout for the vouch post.
# When False, falls back to the classic Embed style.
USE_COMPONENTS_V2 = os.getenv("USE_COMPONENTS_V2", "true").lower() in ("1", "true", "yes")

DB_PATH = "vouches.db"
COUNTER_FILE = "vouch_counter.json"
