import requests
import sqlite3

# Free public API returning cybersecurity books in JSON
API_URL = "https://openlibrary.org/subjects/cybersecurity.json?limit=5"
DB_NAME = "books.db"

def main():
    # 1. Fetch data from the REST API
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    books = data.get("works", [])

    # 2. Connect to local SQLite DB (creates file automatically)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 3. Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    """)

    # 4. Insert records safely using parameterized queries (?)
    for book in books:
        title = book.get("title", "Unknown")
        authors_list = book.get("authors", [])
        author = authors_list[0].get("name", "Unknown") if authors_list else "Unknown"
        pub_year = book.get("first_publish_year", None)

        cursor.execute(
            "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            (title, author, pub_year)
        )

    conn.commit()

    # 5. Read back and display stored data
    print("--- Books Stored in SQLite ---")
    cursor.execute("SELECT id, title, author, publication_year FROM books")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Year: {row[3]}")

    conn.close()

if __name__ == "__main__":
    main()