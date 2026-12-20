import sqlite3

con = sqlite3.connect("library.db")

cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS books(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
author TEXT NOT NULL,
year INTEGER NOT NULL,
available INTEGER NOT NULL DEFAULT 1)""")
con.commit()


cur.execute("""INSERT INTO books IF NOT EXISTS (title, author, year, available) VALUES
('To Kill a Mockingbird', 'Harper Lee', 1960, 1),
('1984', 'George Orwell', 1949, 1),
('The Great Gatsby', 'F. Scott Fitzgerald', 1925, 1)""")
con.commit()

cur.execute("""SELECT * FROM books""")
print(cur.fetchall())

title = input("Enter the title of the book you want to search for: ")

cur.execute("""SELECT * FROM books WHERE title = ?""", (title,))
print(cur.fetchall())

author = input("Enter the author of the book you want to search for: ")

cur.execute("""SELECT * FROM books WHERE author = ?""", (author,))
print(cur.fetchall())

title2 = input("Enter the title of the book you want to search for: ")
title3 = input("Enter the title of the book you want to search for: ")
cur.execute("""UPDATE books SET title = ? WHERE title = ?""", (title2, title3))
print(cur.fetchall())
con.commit()

title4 = input("Enter the title of the book you want to search for: ")
available = cur.execute("""SELECT available FROM books WHERE title = ?""", (title4,))
cur.execute(
    """UPDATE books SET available = ? WHERE title = ?""", (1 - available, title4)
)
print(cur.fetchall())
con.commit()
con.close()
