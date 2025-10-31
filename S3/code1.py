# ایمپورت: pyrogram برای ساخت ربات تلگرام. Client برای ایجاد کلاینت، filters برای فیلتر پیام‌ها.
from pyrogram import Client, filters

# Client: کلاینت ربات رو می‌سازه. bot_token از BotFather، api_id و api_hash از my.telegram.org (واقعی‌ها رو بذار).
app = Client(
    "my_bot",  # نام سشن فایل
    bot_token="243536:1223-y48df9whsdf6",
    api_id=123456789,
    api_hash="123456789:ABCDEFabcdef1234567890"
)

# @app.on_message: هندلر برای پیام‌ها. filters.command("start"): فقط /start رو می‌گیره.
@app.on_message(filters.command("start"))
async def start(client, message):
    # message.reply: پاسخ رو به چت ارسال می‌کنه (با reply به پیام اصلی).
    await message.reply("خوش اومدی! من اولین ربات توام. با /hello تست کن!")

# مشابه، برای /hello.
@app.on_message(filters.command("hello"))
async def hello(client, message):
    # message.from_user.first_name: نام اول کاربر رو می‌گیره.
    await message.reply(f"سلام {message.from_user.first_name}! چطور کمکت کنم؟")

# app.run: ربات رو استارت می‌زنه و منتظر پیام‌ها می‌مونه (polling).
app.run()