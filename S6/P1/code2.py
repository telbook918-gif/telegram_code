# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("ban") & filters.group: فقط /ban در گروه‌ها (& AND).
@app.on_message(filters.command("ban") & filters.group)
async def ban_user(client, message):
    # message.from_user: شیء User فرستنده (اگر باشه).
    if message.from_user:
        # client.get_chat_member(chat_id, user_id): وضعیت عضو رو برمی‌گردونه (ChatMember با status مثل "creator"/"administrator").
        status = (await client.get_chat_member(message.chat.id, message.from_user.id)).status
        if status not in ("creator", "administrator"):  # چک مجوز (فقط creator/admin).
            return await message.reply("فقط مدیرا می‌تونن!")
    # message.sender_chat: شیء Chat فرستنده (برای کانال‌ها)، چک اگر sender_chat آیدی چت باشه.
    elif not (message.sender_chat and message.sender_chat.id == message.chat.id):
        return await message.reply("نمی‌تونم sender رو شناسایی کنم.")
    
    # message.reply_to_message: پیام ریپلای‌شده (از_user.id هدف).
    if not message.reply_to_message or not message.reply_to_message.from_user:
        return await message.reply("روی پیام کاربر موردنظر ریپلای کن.")
    
    try:
        # client.ban_chat_member(chat_id, user_id): کاربر رو از گروه بن می‌کنه (اخراج دائمی).
        await client.ban_chat_member(message.chat.id, message.reply_to_message.from_user.id)
        await message.reply("کاربر اخراج شد!")
    except Exception as e:  # Exception: هندل کلی خطاها (مثل عدم مجوز ربات).
        await message.reply(f"خطا: {e}")

app.run()  # ربات رو استارت می‌زنه (polling).