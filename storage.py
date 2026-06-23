import json
import os
import sqlite3

from config import DB_PATH, COUNTER_FILE


# -------------------------
# Counter JSON
# -------------------------
def load_counter():
    if not os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE, "w") as f:
            json.dump({"last_vouch_no": 0}, f)

    with open(COUNTER_FILE, "r") as f:
        return json.load(f)


def save_counter(data):
    with open(COUNTER_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_next_vouch_no():
    data = load_counter()
    data["last_vouch_no"] += 1
    save_counter(data)
    return data["last_vouch_no"]


def reset_counter(start_from=1):
    data = {"last_vouch_no": start_from - 1}
    save_counter(data)


# -------------------------
# Database
# -------------------------
def db_connect():
    return sqlite3.connect(DB_PATH)


def db_init():
    with db_connect() as con:
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS vouches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                guild_id INTEGER NOT NULL,
                vouch_no INTEGER NOT NULL,
                vouched_by_id INTEGER NOT NULL,
                vouched_for_id INTEGER NOT NULL,
                vouch_text TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        con.commit()


def insert_vouch(
    guild_id,
    vouch_no,
    vouched_by_id,
    vouched_for_id,
    vouch_text,
    created_at,
):
    with db_connect() as con:
        cur = con.cursor()
        cur.execute(
            """
            INSERT INTO vouches
            (guild_id, vouch_no, vouched_by_id, vouched_for_id, vouch_text, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (guild_id, vouch_no, vouched_by_id, vouched_for_id, vouch_text, created_at),
        )
        con.commit()
