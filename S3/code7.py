# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.text & filters.regex(r"سلام|درود"): متن شامل "سلام" یا "درود" (regex برای matching الگو).
@app.on_message(filters.text & filters.regex(r"سلام|درود"))
async def greet(client, message):
    await message.reply("سلام! چطور می‌تونم بهت کمک کنم?")  # reply: پاسخ به چت.

# @app.on_message: هندلر. filters.photo: فقط پیام‌های عکس.
@app.on_message(filters.photo)
async def photo_reply(client, message):
    await message.reply("عکس قشنگیه! یه توضیح براش بنویس.")

app.run()  # ربات رو استارت می‌زنه (polling).