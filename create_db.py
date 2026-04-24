"""
create_db.py  –  Initialise (or re-initialise) the canteen database.

Run once before starting the Flask server:
    python create_db.py
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "canteen.db")


def create_tables(conn: sqlite3.Connection) -> None:
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS menu (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            item    TEXT    NOT NULL,
            price   INTEGER NOT NULL CHECK(price > 0),
            qty     INTEGER NOT NULL CHECK(qty >= 0)
        );

        CREATE TABLE IF NOT EXISTS orders (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            student    TEXT    NOT NULL,
            item       TEXT    NOT NULL,
            qty        INTEGER NOT NULL CHECK(qty > 0),
            token      INTEGER NOT NULL,
            status     TEXT    NOT NULL DEFAULT 'Waiting'
                           CHECK(status IN ('Waiting','Preparing','Ready','Collected')),
            created_at TEXT    NOT NULL DEFAULT (datetime('now','localtime'))
        );
    """)


def seed_menu(conn: sqlite3.Connection) -> None:
    """Insert sample menu items only if the table is empty."""
    if conn.execute("SELECT COUNT(*) FROM menu").fetchone()[0] > 0:
        return

    sample_items = [
        ("Chicken Biryani",       80, 30),
        ("Veg Thali",             50, 40),
        ("Egg Fried Rice",        60, 25),
        ("Paneer Butter Masala",  70, 20),
        ("Cold Coffee",           30, 50),
        ("Samosa (2 pc)",         20, 60),
    ]

    conn.executemany(
        "INSERT INTO menu (item, price, qty) VALUES (?, ?, ?)",
        sample_items,
    )
    print(f"  ✔ Seeded {len(sample_items)} menu items.")


def main() -> None:
    print(f"Initialising database at: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    create_tables(conn)
    seed_menu(conn)
    conn.commit()
    conn.close()
    print("Database ready ✅")


if __name__ == "__main__":
    main()
