import os
import sqlite3
from datetime import date

from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "expense_tracker.db")

CATEGORIES = [
    "Food",
    "Transport",
    "Bills",
    "Health",
    "Entertainment",
    "Shopping",
    "Other",
]


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        )
        """
    )
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()

    existing = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if existing > 0:
        conn.close()
        return

    cursor = conn.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", generate_password_hash("demo123")),
    )
    user_id = cursor.lastrowid

    year, month = date.today().year, date.today().month
    sample_expenses = [
        (user_id, 12.50, "Food", f"{year:04d}-{month:02d}-01", "Groceries"),
        (user_id, 45.00, "Transport", f"{year:04d}-{month:02d}-04", "Fuel"),
        (user_id, 89.99, "Bills", f"{year:04d}-{month:02d}-07", "Electricity bill"),
        (user_id, 25.00, "Health", f"{year:04d}-{month:02d}-10", "Pharmacy"),
        (user_id, 15.75, "Entertainment", f"{year:04d}-{month:02d}-13", "Movie tickets"),
        (user_id, 60.00, "Shopping", f"{year:04d}-{month:02d}-16", "New shoes"),
        (user_id, 8.25, "Other", f"{year:04d}-{month:02d}-19", "Miscellaneous"),
        (user_id, 32.40, "Food", f"{year:04d}-{month:02d}-22", "Restaurant dinner"),
    ]

    conn.executemany(
        """
        INSERT INTO expenses (user_id, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?)
        """,
        sample_expenses,
    )

    conn.commit()
    conn.close()
