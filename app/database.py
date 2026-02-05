import sqlite3

DB_NAME = 'shop.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    # Users (PIN-based authentication)
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pin TEXT NOT NULL
    )''')
    # Customers
    c.execute('''CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        mobile TEXT NOT NULL,
        device TEXT NOT NULL,
        sale_date TEXT NOT NULL
    )''')
    # Installments
    c.execute('''CREATE TABLE IF NOT EXISTS installments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        due_date TEXT NOT NULL,
        paid_amount REAL NOT NULL,
        FOREIGN KEY(customer_id) REFERENCES customers(id)
    )''')
    # Sales
    c.execute('''CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        total_amount REAL NOT NULL,
        advance REAL NOT NULL,
        months INTEGER NOT NULL,
        profit REAL NOT NULL,
        FOREIGN KEY(customer_id) REFERENCES customers(id)
    )''')
    conn.commit()
    conn.close()
