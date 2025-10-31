# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# sqlite3: برای دیتابیس SQLite (فایل‌بیس، سبک).
import sqlite3

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# init_stats_db: جدول user_stats رو می‌سازه (IF NOT EXISTS).
def init_stats_db():
    # sqlite3.connect: اتصال به دیتابیس (stats.db می‌سازه اگر نباشه).
    conn = sqlite3.connect("stats.db")
    cursor = conn.cursor()
    # cursor.execute: CREATE TABLE با user_id (کلید اصلی) و message_count.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_stats (
            user_id INTEGER PRIMARY KEY,
            message_count INTEGER
        )
    """)
    conn.commit()  # تغییرات رو ذخیره می‌کنه.
    conn.close()  # اتصال رو می‌بنده.

# update_stats: شمارنده پیام کاربر رو افزایش می‌ده (INSERT OR IGNORE + UPDATE).
def update_stats(user_id):
    conn = sqlite3.connect("stats.db")
    cursor = conn.cursor()
    # cursor.execute: INSERT OR IGNORE (اگر کاربر جدید، با count=0).
    cursor.execute(
        "INSERT OR IGNORE INTO user_stats (user_id, message_count) VALUES (?, 0)",
        (user_id,)
    )
    # cursor.execute: UPDATE count +1 برای کاربر.
    cursor.execute(
        "UPDATE user_stats SET message_count = message_count + 1 WHERE user_id = ?",
        (user_id,)
    )
    conn.commit()
    conn.close()

# get_stats: همه آمارها رو برمی‌گردونه (SELECT).
def get_stats():
    conn = sqlite3.connect("stats.db")
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, message_count FROM user_stats")
    # cursor.fetchall: همه ردیف‌ها رو به عنوان tuple لیست برمی‌گردونه.
    stats = cursor.fetchall()
    conn.close()
    return stats

init_stats_db()  # جدول رو اولیه‌سازی می‌کنه.

# @app.on_message: هندلر. filters.command("stats"): فقط /stats.
@app.on_message(filters.command("stats"))
async def show_stats(client, message):
    stats = get_stats()
    response = "آمار کاربرا:\n"
    for stat in stats:
        # stat[0]/stat[1]: ایندکس tuple (آیدی/تعداد).
        response += f"آیدی: {stat[0]}، تعداد پیام: {stat[1]}\n"
    await message.reply(response or "هیچ آماری نیست!")  # reply: لیست یا خالی.

# @app.on_message: هندلر. filters.text: هر پیام متنی.
@app.on_message(filters.text)
async def track_messages(client, message):
    # message.from_user.id: آیدی فرستنده.
    update_stats(message.from_user.id)
    await message.reply("پیامت ثبت شد!")  # reply: تأیید به چت.

app.run()  # ربات رو استارت می‌زنه (polling).