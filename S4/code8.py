# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("ban") & filters.group: فقط /ban در گروه‌ها.
@app.on_message(filters.command("ban") & filters.group)
async def ban_user(client, message):
    # client.get_chat_member(chat_id, user_id): وضعیت عضو رو برمی‌گردونه (ChatMember object با status مثل "creator"/"administrator").
    user_status = await client.get_chat_member(message.chat.id, message.from_user.id)
    if user_status.status in ["creator", "administrator"]:  # چک مجوز (فقط creator/admin).
        if message.reply_to_message:  # message.reply_to_message: پیام ریپلای‌شده (از_user.id هدف).
            target_user = message.reply_to_message.from_user.id
            # client.ban_chat_member(chat_id, user_id): کاربر رو از گروه بن می‌کنه (اخراج دائمی).
            await client.ban_chat_member(message.chat.id, target_user)
            await message.reply(f"کاربر {target_user} اخراج شد!")
        else:
            await message.reply("لطفاً روی پیام کاربر موردنظر ریپلای کنید.")
    else:
        await message.reply("فقط مدیرا می‌تونن این دستور رو اجرا کنن!")

app.run()  # ربات رو استارت می‌زنه (polling).