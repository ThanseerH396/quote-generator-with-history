from flask import Flask, render_template
import sqlite3
import requests
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "quotes.db")

API_URL = "https://api.adviceslip.com/advice"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE,
            author TEXT,
            fetched_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def get_history():
    conn = get_db_connection()

    history = conn.execute(
        "SELECT * FROM quotes ORDER BY id DESC LIMIT 10"
    ).fetchall()

    conn.close()
    return history


@app.route("/")
def home():
    history = get_history()
    current_quote = history[0] if history else None

    return render_template(
        "index.html",
        history=history,
        current_quote=current_quote,
        message=None
    )


@app.route("/new")
def new_quote():

    message = None

    try:
        response = requests.get(
            API_URL,
            timeout=10,
            headers={"User-Agent": "QuoteGenerator/1.0"}
        )

        response.raise_for_status()

        data = response.json()

        quote_text = data["slip"]["advice"]
        author = "Advice Slip #" + str(data["slip"]["id"])

        conn = get_db_connection()

        existing = conn.execute(
            "SELECT id FROM quotes WHERE text = ?",
            (quote_text,)
        ).fetchone()

        if existing is None:

            conn.execute(
                """
                INSERT INTO quotes (text, author, fetched_at)
                VALUES (?, ?, ?)
                """,
                (
                    quote_text,
                    author,
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                )
            )

            conn.commit()
            message = "New quote added successfully!"

        else:
            message = "This quote is already in your history."

        conn.close()

    except (requests.RequestException, ValueError, KeyError):
        message = "Sorry! Unable to fetch a quote. Please try again."

    history = get_history()
    current_quote = history[0] if history else None

    return render_template(
        "index.html",
        history=history,
        current_quote=current_quote,
        message=message
    )


create_table()


if __name__ == "__main__":
    app.run()
