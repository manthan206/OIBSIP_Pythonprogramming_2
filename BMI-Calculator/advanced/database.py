
import sqlite3
from pathlib import Path
from datetime import datetime

# Store database in the main project folder
DB_PATH = Path(__file__).resolve().parent.parent / "bmi_data.db"


def connect_db():
    """Create a database connection."""
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    """Create users and BMI records tables."""

    try:
        with connect_db() as conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS bmi_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    weight REAL NOT NULL CHECK(weight > 0),
                    height REAL NOT NULL CHECK(height > 0),
                    bmi REAL NOT NULL,
                    category TEXT NOT NULL,
                    recorded_at TEXT NOT NULL,
                    FOREIGN KEY(user_id)
                        REFERENCES users(id)
                        ON DELETE CASCADE
                )
            """)

        print("Database initialized successfully!")
        return True

    except sqlite3.Error as error:
        raise RuntimeError(
            f"Database initialization failed: {error}"
        )


def add_user(name):
    """Add a user or return the existing user's ID."""

    name = name.strip()

    if not name:
        raise ValueError("Username cannot be empty.")

    try:
        with connect_db() as conn:

            conn.execute(
                "INSERT OR IGNORE INTO users (name) VALUES (?)",
                (name,)
            )

            cursor = conn.execute(
                "SELECT id FROM users WHERE name = ?",
                (name,)
            )

            result = cursor.fetchone()

            if result is None:
                raise RuntimeError("Unable to retrieve user ID.")

            return result[0]

    except sqlite3.Error as error:
        raise RuntimeError(f"Could not add user: {error}")


def get_users():
    """Retrieve all registered users."""

    try:
        with connect_db() as conn:

            cursor = conn.execute(
                "SELECT id, name FROM users ORDER BY name"
            )

            return cursor.fetchall()

    except sqlite3.Error as error:
        raise RuntimeError(f"Could not retrieve users: {error}")


def save_record(user_id, weight, height, bmi, category):
    """Save a demonstration BMI record."""

    try:
        with connect_db() as conn:

            conn.execute("""
                INSERT INTO bmi_records
                (user_id, weight, height, bmi, category, recorded_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                user_id,
                weight,
                height,
                bmi,
                category,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

        return True

    except sqlite3.Error as error:
        raise RuntimeError(f"Could not save record: {error}")


def get_history(user_id):
    """Retrieve records belonging to one user."""

    try:
        with connect_db() as conn:

            cursor = conn.execute("""
                SELECT id, weight, height, bmi, category, recorded_at
                FROM bmi_records
                WHERE user_id = ?
                ORDER BY recorded_at ASC, id ASC
            """, (user_id,))

            return cursor.fetchall()

    except sqlite3.Error as error:
        raise RuntimeError(f"Could not retrieve history: {error}")
