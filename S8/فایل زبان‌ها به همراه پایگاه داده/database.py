# ایمپورت sqlite3: کتابخانه استاندارد برای دیتابیس SQLite (فایل‌بیس).
import sqlite3

# init_db: جدول users رو می‌سازه (IF NOT EXISTS: اگر نباشه).
def init_db():
    # sqlite3.connect: اتصال به دیتابیس (users.db می‌سازه اگر نباشه).
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()  # conn.cursor: cursor برای اجرای SQL.
    # cursor.execute: CREATE TABLE با user_id کلید اصلی و language متن.
    cursor.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, language TEXT)")
    conn.commit()  # تغییرات رو ذخیره می‌کنه.
    conn.close()  # اتصال رو می‌بنده.

# set_language: زبان کاربر رو ذخیره/به‌روزرسانی می‌کنه.
def set_language(user_id, language):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # cursor.execute: INSERT OR REPLACE (جایگزین اگر وجود داشته باشه؛ ? امن).
    cursor.execute("INSERT OR REPLACE INTO users (user_id, language) VALUES (?, ?)", (user_id, language))
    conn.commit()
    conn.close()

# get_language: زبان کاربر رو از DB برمی‌گردونه (یا "fa" پیش‌فرض).
def get_language(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # cursor.execute: SELECT با WHERE. cursor.fetchone: اولین ردیف رو tuple برمی‌گردونه.
    cursor.execute("SELECT language FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    conn.close()
    # result[0]: مقدار language (if result: چک وجود، else "fa").
    return result[0] if result else "fa"