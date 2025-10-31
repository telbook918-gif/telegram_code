# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# os: برای چک فایل و permissions.
import os

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_account", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")

# @app.on_message: هندلر. filters.command("check_security") & filters.private: فقط /check_security در DM.
@app.on_message(filters.command("check_security") & filters.private)
async def check_security(client, message):
    session_file = "my_account.session"  # نام فایل سشن پیش‌فرض.
    if os.path.exists(session_file):  # os.path.exists: چک وجود فایل (True/False).
        file_size = os.path.getsize(session_file)  # os.path.getsize: اندازه فایل رو برمی‌گردونه (bytes).
        file_perm = oct(os.stat(session_file).st_mode)[-3:]  # os.stat: stat فایل (st_mode: permissions). oct: به octal تبدیل، [-3:]: 3 رقم آخر (مثل 600).
        await message.reply(
            f"فایل session پیدا شد.\nاندازه: {file_size} بایت\nسطح دسترسی: {file_perm}\n"
            "مطمئن شو این فایل فقط برای تو قابل دسترسیه!"
        )
    else:
        await message.reply("فایل session نیست! دوباره لاگین کن.")

app.run()  # self-bot رو استارت می‌زنه (polling).