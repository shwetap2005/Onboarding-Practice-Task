
import sqlite3
from pathlib import Path

# Store the database inside the backend folder
DB_PATH = Path(__file__).parent / "queue.db"


def get_connection():
    """Create and return a connection to the SQLite database."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Create the cases table if it does not already exist."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS cases (
                case_id TEXT PRIMARY KEY,
                assay TEXT NOT NULL,
                review_status TEXT NOT NULL,
                blocked INTEGER NOT NULL,
                unlocked INTEGER NOT NULL
            )
        """)


if __name__ == "__main__":
    create_table()
    print("Database and cases table created successfully!")
