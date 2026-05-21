import mysql.connector
from datetime import datetime

def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Richa",  
        database="libraryyy"
    )

#Manage Books
def get_author_id(author_name):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM authors WHERE name = %s", (author_name,))
    result = cursor.fetchone()

    if result:
        author_id = result[0]
    else:
        cursor.execute("INSERT INTO authors (name) VALUES (%s)", (author_name,))
        conn.commit()
        author_id = cursor.lastrowid

    conn.close()
    return author_id


def get_category_id(category_name):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM categories WHERE name = %s", (category_name,))
    result = cursor.fetchone()

    if result:
        category_id = result[0]
    else:
        cursor.execute("INSERT INTO categories (name) VALUES (%s)", (category_name,))
        conn.commit()
        category_id = cursor.lastrowid

    conn.close()
    return category_id

def add_book(title, author_name, category_name, quantity):
    author_id = get_author_id(author_name)
    category_id = get_category_id(category_name)

    conn = create_connection()
    cursor = conn.cursor()
    query = "INSERT INTO books (title, author_id, category_id, quantity) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (title, author_id, category_id, quantity))
    conn.commit()
    conn.close()

def delete_book(book_id):
    conn = create_connection()
    cursor = conn.cursor()
    query = "DELETE FROM books WHERE id = %s"
    cursor.execute(query, (book_id,))
    conn.commit()
    conn.close()

def fetch_books():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    result = cursor.fetchall()
    conn.close()
    return result

#Admin Dashboard
def get_total_books():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM books")
    total = cursor.fetchone()[0]
    conn.close()
    return total

def get_total_categories():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM categories")
    total = cursor.fetchone()[0]
    conn.close()
    return total

def get_total_authors():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM authors")
    total = cursor.fetchone()[0]
    conn.close()
    return total

def get_issued_books_count():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM issued_books")
    total = cursor.fetchone()[0]
    conn.close()
    return total

def fetch_books():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT books.id, books.title, authors.name AS author, categories.name AS category, books.quantity
    FROM books
    LEFT JOIN authors ON books.author_id = authors.id
    LEFT JOIN categories ON books.category_id = categories.id
""")

    result = cursor.fetchall()
    conn.close()
    return result

def fetch_authors():
    conn = create_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT name FROM authors")
        authors = cursor.fetchall()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        authors = []
    finally:
        cursor.close()
        conn.close()
    return authors


def fetch_categories():
    conn = create_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT name FROM categories")
        categories = cursor.fetchall()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        categories = []
    finally:
        cursor.close()
        conn.close()
    return categories

def fetch_issued_books():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Richa',
        database='libraryyy'
    )
    cursor = conn.cursor()
    try:
        cursor.execute("""
    SELECT issued_books.id, books.title, issued_books.issued_to, issued_books.issue_date
    FROM issued_books
    LEFT JOIN books ON issued_books.book_id = books.id
""")
        issued_books = cursor.fetchall()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        issued_books = []
    finally:
        cursor.close()
        conn.close()
    return issued_books

#Login
def validate_admin(email, password):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM admin WHERE email = %s AND password = %s", (email, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None


