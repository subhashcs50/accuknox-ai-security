import csv
import sqlite3

CSV_FILE = "users.csv"
DB_NAME = "users.db"

def main():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                (row["name"].strip(), row["email"].strip())
            )

    conn.commit()

    # Display imported rows to verify
    print("--- Users Imported into SQLite ---")
    cursor.execute("SELECT id, name, email FROM users")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]}")

    conn.close()

if __name__ == "__main__":
    main()