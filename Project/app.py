import sqlite3
from tkinter import *
from tkinter import messagebox

# ==========================
# DATABASE
# ==========================

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    status TEXT
)
""")

conn.commit()

# ==========================
# FUNCTIONS
# ==========================

def load_books():

    book_list.delete(0, END)

    cursor.execute("SELECT * FROM books")

    rows = cursor.fetchall()

    for row in rows:
        book_list.insert(END, row)

def add_book():

    title = title_entry.get()
    author = author_entry.get()

    if title == "" or author == "":
        messagebox.showerror(
            "Error",
            "All fields required!"
        )
        return

    cursor.execute(
        """
        INSERT INTO books(title, author, status)
        VALUES (?, ?, ?)
        """,
        (title, author, "Available")
    )

    conn.commit()

    load_books()

    clear_fields()

def issue_book():

    try:

        selected = book_list.get(
            book_list.curselection()
        )

        cursor.execute(
            """
            UPDATE books
            SET status='Issued'
            WHERE id=?
            """,
            (selected[0],)
        )

        conn.commit()

        load_books()

    except:
        messagebox.showwarning(
            "Warning",
            "Select a book!"
        )

def return_book():

    try:

        selected = book_list.get(
            book_list.curselection()
        )

        cursor.execute(
            """
            UPDATE books
            SET status='Available'
            WHERE id=?
            """,
            (selected[0],)
        )

        conn.commit()

        load_books()

    except:
        messagebox.showwarning(
            "Warning",
            "Select a book!"
        )

def delete_book():

    try:

        selected = book_list.get(
            book_list.curselection()
        )

        cursor.execute(
            "DELETE FROM books WHERE id=?",
            (selected[0],)
        )

        conn.commit()

        load_books()

    except:
        messagebox.showwarning(
            "Warning",
            "Select a book!"
        )

def search_book():

    keyword = search_entry.get()

    book_list.delete(0, END)

    cursor.execute(
        """
        SELECT * FROM books
        WHERE title LIKE ?
        """,
        ('%' + keyword + '%',)
    )

    rows = cursor.fetchall()

    for row in rows:
        book_list.insert(END, row)

def clear_fields():

    title_entry.delete(0, END)
    author_entry.delete(0, END)

# ==========================
# GUI
# ==========================

root = Tk()

root.title("Library Management System Pro")

root.geometry("800x650")

Label(
    root,
    text="📚 Library Management System",
    font=("Arial", 20, "bold")
).pack(pady=10)

# Search

search_entry = Entry(root, width=50)
search_entry.pack(pady=5)

Button(
    root,
    text="Search Book",
    command=search_book
).pack()

# Title

Label(root, text="Book Title").pack()

title_entry = Entry(root, width=50)
title_entry.pack()

# Author

Label(root, text="Author").pack()

author_entry = Entry(root, width=50)
author_entry.pack()

# Buttons

Button(
    root,
    text="Add Book",
    width=20,
    command=add_book
).pack(pady=5)

Button(
    root,
    text="Issue Book",
    width=20,
    command=issue_book
).pack(pady=5)

Button(
    root,
    text="Return Book",
    width=20,
    command=return_book
).pack(pady=5)

Button(
    root,
    text="Delete Book",
    width=20,
    command=delete_book
).pack(pady=5)

# Listbox

book_list = Listbox(
    root,
    width=100,
    height=20
)

book_list.pack(pady=20)

load_books()

root.mainloop()

conn.close()