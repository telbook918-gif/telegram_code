# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.new_chat_members & filters.group: فقط اعضا جدید در گروه‌ها (& AND).
@app.on_message(filters.new_chat_members & filters.group)
async def welcome(client, message):
    # message.new_chat_members: لیست کاربران جدید اضافه‌شده به گروه.
    for user in message.new_chat_members:
        # user.first_name: نام اول کاربر.
        await message.reply(f"خوش اومدی {user.first_name} به گروه!.")  # reply: پاسخ به چت.

app.run()  # ربات رو استارت می‌زنه (polling).