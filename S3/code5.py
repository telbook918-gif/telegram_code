# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.text & filters.group: فقط متن در گروه‌ها .
@app.on_message(filters.text & filters.group)
async def group_message(client, message):
    # message.reply: پاسخ رو به چت ارسال می‌کنه. f-string: متن پیام رو اکو می‌کنه.
    await message.reply(f"پیام تو گروه: {message.text}")

app.run()  # ربات رو استارت می‌زنه (polling).