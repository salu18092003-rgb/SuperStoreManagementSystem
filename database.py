import sqlite3

def connect_db():
    return sqlite3.connect("store.db")

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            price REAL,
            stock INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            quantity INTEGER,
            total REAL,
            sale_date TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_product(name, category, price, stock):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products(name, category, price, stock)
        VALUES (?, ?, ?, ?)
    """, (name, category, price, stock))

    conn.commit()
    conn.close()


def get_products():
    conn = connect_db()

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()
    conn.close()

    return products


def update_stock(product_id, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products
        SET stock = stock - ?
        WHERE id = ? AND stock >= ?
    """, (quantity, product_id, quantity))

    success = cursor.rowcount > 0

    conn.commit()
    conn.close()

    return success