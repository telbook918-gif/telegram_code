# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# sqlite3: برای دیتابیس SQLite (فایل‌بیس).
import sqlite3
# datetime: برای کار با تاریخ/زمان.
from datetime import datetime

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=21612565, api_hash="d5c851ae1170ac168f6ac04ad085da12", bot_token="8089970357:AAEnKVXTbM-RRDNQz8DpCm2H38jplmkDP8w")

# save_user: کاربر رو در DB ذخیره/به‌روزرسانی می‌کنه.
def save_user(user_id, username, first_name):
    # sqlite3.connect: اتصال به دیتابیس (bot.db می‌سازه اگر نباشه).
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    # datetime.now: زمان فعلی رو می‌گیره. strftime: فرمت به string (YYYY-MM-DD HH:MM:SS).
    join_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # cursor.execute: INSERT OR REPLACE (اگر user_id وجود داشته باشه، جایگزین می‌کنه؛ پارامترها با ? امن).
    cursor.execute(
        "INSERT OR REPLACE INTO users (user_id, username, first_name, join_date) VALUES (?, ?, ?, ?)",
        (user_id, username, first_name, join_date)
    )
    conn.commit()  # تغییرات رو ذخیره می‌کنه.
    conn.close()  # اتصال رو می‌بنده.

# get_users: لیست کاربران رو از DB برمی‌گردونه.
def get_users():
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    # cursor.execute: SELECT همه ستون‌ها از جدول users.
    cursor.execute("SELECT user_id, username, first_name, join_date FROM users")
    # cursor.fetchall: همه ردیف‌ها رو به عنوان tuple لیست برمی‌گردونه.
    users = cursor.fetchall()
    conn.close()
    return users

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    # message.from_user: شیء User فرستنده (id/username/first_name).
    user = message.from_user
    save_user(user.id, user.username, user.first_name)
    await message.reply(f"خوش اومدی {user.first_name}! اطلاعاتت ذخیره شد.")  # reply: پاسخ به چت.

# @app.on_message: هندلر. filters.command("users"): فقط /users.
@app.on_message(filters.command("users"))
async def list_users(client, message):
    users = get_users()
    response = "کاربرای ثبت‌شده:\n"
    for user in users:
        # user[0]/user[1]/etc: ایندکس tuple (آیدی/یوزرنیم/نام/تاریخ). or 'نداره': اگر None، متن جایگزین.
        response += f"آیدی: {user[0]}، نام: {user[2]}، یوزرنیم: {user[1] or 'نداره'}، تاریخ: {user[3]}\n"
    await message.reply(response or "هیچ کاربری نیست!")  # reply: لیست یا پیام خالی.

app.run()  # ربات رو استارت می‌زنه (polling).