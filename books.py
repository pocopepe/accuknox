import sqlite3

import requests

API_URL = "https://assignment-mock-api.avijusanjai.workers.dev/books"


def fetch_books():
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()
    books = response.json()
    if not isinstance(books, list):
        raise ValueError("expected a list of books")
    return books


def is_text(value):
    return isinstance(value, str) and value.isprintable() and value.strip() != ""


def is_valid(book):
    if not isinstance(book, dict):
        return False
    book_id = book.get("id")
    authors = book.get("authors") or []
    year = book.get("year")
    return (
        type(book_id) is int and 0 < book_id < 10**12
        and is_text(book.get("title"))
        and isinstance(authors, list) and all(is_text(a) for a in authors)
        and (year is None or (type(year) is int and -5000 < year < 2100))
    )


def save_books(conn, books):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS books "
        "(id INTEGER PRIMARY KEY, title TEXT, author TEXT, year INTEGER)"
    )
    for book in books:
        if not is_valid(book):
            print("Skipped invalid book:", book)
            continue
        author = ", ".join(book.get("authors") or ["Unknown"])
        # id is the primary key, so a rerun replaces rows instead of duplicating
        conn.execute(
            "INSERT OR REPLACE INTO books VALUES (?, ?, ?, ?)",
            (book["id"], book["title"], author, book.get("year")),
        )
    conn.commit()


def show_books(conn):
    for title, author, year in conn.execute("SELECT title, author, year FROM books ORDER BY year"):
        print(f"{year or 'unknown'} | {title} | {author}")


def main():
    try:
        books = fetch_books()
    except (requests.RequestException, ValueError) as error:
        print("Could not fetch books:", error)
        return

    conn = sqlite3.connect("books.db")
    save_books(conn, books)
    show_books(conn)
    conn.close()


if __name__ == "__main__":
    main()
