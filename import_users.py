import csv
import sqlite3

CSV_FILE = "data/users.csv"


def import_users(conn, rows):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users "
        "(id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE)"
    )
    added = 0
    with conn:  # all or nothing
        for row in rows:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            user, _, domain = email.partition("@")
            if not name or not user or "." not in domain:
                print("Skipped invalid row:", row)
                continue

            result = conn.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email)
            )
            if result.rowcount == 1:
                added += 1
            else:
                print("Skipped duplicate email:", email)
    return added


def main():
    conn = sqlite3.connect("users.db")
    try:
        # utf-8-sig so csv files saved from excel work too
        with open(CSV_FILE, newline="", encoding="utf-8-sig") as file:
            added = import_users(conn, csv.DictReader(file))
    except (OSError, UnicodeDecodeError) as error:
        print("Could not import, nothing was saved:", error)
        return
    print(f"Added {added} users")


if __name__ == "__main__":
    main()
