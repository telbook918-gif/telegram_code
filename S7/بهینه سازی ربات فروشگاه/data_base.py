# ایمپورت sqlite3: کتابخانه استاندارد برای دیتابیس SQLite (فایل‌بیس، سبک).
import sqlite3

# init_cart_db: جدول cart رو می‌سازه (IF NOT EXISTS: اگر نباشه).
def init_cart_db():
    # sqlite3.connect: اتصال به دیتابیس (cart.db می‌سازه اگر نباشه).
    conn = sqlite3.connect("cart.db")
    cursor = conn.cursor()  # conn.cursor: cursor برای اجرای SQL.
    # cursor.execute: CREATE TABLE با PRIMARY KEY ترکیبی (user_id + product_id).
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cart (
            user_id INTEGER,
            product_id TEXT,
            quantity INTEGER,
            PRIMARY KEY (user_id, product_id)
        )
    """)
    conn.commit()  # تغییرات رو ذخیره می‌کنه.
    conn.close()  # اتصال رو می‌بنده.

# add_to_cart: محصول رو به سبد اضافه/به‌روزرسانی می‌کنه (quantity پیش‌فرض=1).
def add_to_cart(user_id, product_id, quantity=1):
    conn = sqlite3.connect("cart.db")
    cursor = conn.cursor()
    # cursor.execute: INSERT OR REPLACE (جایگزین اگر وجود داشته باشه؛ ? پارامترهای امن).
    cursor.execute("""
        INSERT OR REPLACE INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)
    """, (user_id, product_id, quantity))
    conn.commit()
    conn.close()

# get_cart: سبد کاربر رو برمی‌گردونه (لیست tuple: (product_id, quantity)).
def get_cart(user_id):
    conn = sqlite3.connect("cart.db")
    cursor = conn.cursor()
    # cursor.execute: SELECT با WHERE (cursor.fetchall: همه ردیف‌ها رو tuple لیست برمی‌گردونه).
    cursor.execute("SELECT product_id, quantity FROM cart WHERE user_id = ?", (user_id,))
    products = [(row[0], row[1]) for row in cursor.fetchall()]  # list comprehension: استخراج ایندکس‌ها.
    conn.close()
    return products

# clear_cart: سبد کاربر رو پاک می‌کنه (DELETE).
def clear_cart(user_id):
    conn = sqlite3.connect("cart.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cart WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()