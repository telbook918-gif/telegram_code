# ایمپورت sqlite3: کتابخانه استاندارد پایتون برای دیتابیس SQLite (فایل‌بیس، سبک).
import sqlite3

# sqlite3.connect: اتصال به دیتابیس (فایل "bot.db" می‌سازه اگر نباشه).
conn = sqlite3.connect("bot.db")
# conn.cursor: cursor برای اجرای SQL کوئری‌ها (اجرا و fetch داده).
cursor = conn.cursor()

# cursor.execute: اجرای SQL (CREATE TABLE IF NOT EXISTS: جدول users رو می‌سازه اگر نباشه).
# جدول: user_id (کلید اصلی)، username/first_name (متن)، join_date (تاریخ).
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        username TEXT,
        first_name TEXT,
        join_date TEXT
    )
""")
# conn.commit: تغییرات (مثل ساخت جدول) رو ذخیره می‌کنه.
conn.commit()
# conn.close: اتصال رو می‌بنده (مهم برای آزادسازی منابع).
conn.close()