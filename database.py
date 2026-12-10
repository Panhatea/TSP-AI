import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).parent / "chat_history.db"


# Create the database
def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message TEXT NOT NULL,
                response TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


# Save messages and AI responses
def save_chat(message, response):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO conversations (message, response)
            VALUES (?, ?)
        """, (message, response))


# Retrieve conversation history
def get_history():
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM conversations
            ORDER BY id ASC
        """).fetchall()

        return [dict(row) for row in rows]


# Delete conversation history
def clear_history():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DELETE FROM conversations")


# Initialise database
init_db()