import sqlite3


class Library:
    def __init__(self, db_name):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()

    def add_book(self, title, author, year):
        self.cursor.execute(
            """INSERT INTO books (title, author, year) VALUES (?, ?, ?)""",
            (title, author, year),
        )
        self.conn.commit()

    def search_by_title(self, title):
        self.cursor.execute("""SELECT * FROM books WHERE title = ?""", (title,))
        return self.cursor.fetchall()

    def search_by_author(self, author):
        self.cursor.execute("""SELECT * FROM books WHERE author = ?""", (author,))
        return self.cursor.fetchall()

    def update_book_title(self, old_title, new_title):
        self.cursor.execute(
            """UPDATE books SET title = ? WHERE title = ?""", (new_title, old_title)
        )
        self.conn.commit()

    def toggle_availability(self, title):
        available = self.cursor.execute(
            """SELECT available FROM books WHERE title = ?""", (title,)
        ).fetchone()[0]
        self.cursor.execute(
            """UPDATE books SET available = ? WHERE title = ?""",
            (1 - available, title),
        )
        self.conn.commit()

    def close_connection(self):
        self.conn.close()
