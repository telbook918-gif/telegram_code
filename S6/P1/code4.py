# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

BANNED_WORDS = ["فروش", "تبلیغ"]  # لیست کلمات ممنوعه.

# @app.on_message: هندلر. filters.new_chat_members & filters.group: اعضا جدید در گروه‌ها (& AND).
@app.on_message(filters.new_chat_members & filters.group)
async def welcome(client, message):
    # message.new_chat_members: لیست کاربران جدید.
    for user in message.new_chat_members:
        await message.reply(f"خوش اومدی {user.first_name} به گروه!.")  # reply: پاسخ به چت.

# @app.on_message: هندلر. filters.command("ban") & filters.group: /ban در گروه‌ها.
@app.on_message(filters.command("ban") & filters.group)
async def ban_user(client, message):
    # client.get_chat_member: وضعیت فرستنده رو چک می‌کنه (status: "creator"/"administrator").
    if message.from_user:
        status = (await client.get_chat_member(message.chat.id, message.from_user.id)).status
        if status not in ("creator", "administrator"):
            return await message.reply("فقط مدیرا می‌تونن!")
    elif not (message.sender_chat and message.sender_chat.id == message.chat.id):
        return await message.reply("نمی‌تونم sender رو شناسایی کنم.")
    
    # message.reply_to_message: پیام ریپلای‌شده (از_user.id هدف).
    if not message.reply_to_message or not message.reply_to_message.from_user:
        return await message.reply("روی پیام کاربر موردنظر ریپلای کن.")
    
    try:
        # client.ban_chat_member: کاربر رو بن می‌کنه.
        await client.ban_chat_member(message.chat.id, message.reply_to_message.from_user.id)
        await message.reply("کاربر اخراج شد!")
    except Exception as e:
        await message.reply(f"خطا: {e}")

# @app.on_message: هندلر. filters.text & filters.group: متن در گروه‌ها.
@app.on_message(filters.text & filters.group)
async def filter_spam(client, message):
    # any(...): چک کلمات ممنوعه در lower(text). message.entities: entityها (لینک/بولد).
    if any(word in message.text.lower() for word in BANNED_WORDS) or message.entities:
        await message.delete()  # message.delete: پیام رو حذف می‌کنه.
        await client.send_message(message.chat.id, "پیام اسپم پاک شد!")  # send_message: هشدار به چت.

app.run()  # ربات رو استارت می‌زنه (polling).