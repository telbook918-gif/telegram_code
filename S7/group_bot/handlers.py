# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# utils/config: توابع/متغیرهای سفارشی (is_admin/log_action از utils، BANNED_WORDS از config).
from utils import is_admin, log_action
from config import BANNED_WORDS

# welcome: هندلر برای اعضا جدید (filters.new_chat_members & filters.group در دکوراتور اصلی).
async def welcome(client, message):
    # message.new_chat_members: لیست کاربران جدید.
    for user in message.new_chat_members:
        await message.reply(f"خوش اومدی {user.first_name} به گروه!.")  # reply: پاسخ به چت.

# ban_user: هندلر برای بن (filters.command("ban") & filters.group در دکوراتور اصلی).
async def ban_user(client, message):
    if message.from_user:
        # client.get_chat_member: وضعیت عضو رو برمی‌گردونه (status: "creator"/"administrator").
        status = (await client.get_chat_member(message.chat.id, message.from_user.id)).status
        if status not in ("creator", "administrator"):
            return await message.reply("فقط مدیرا می‌تونن!")
    elif not (message.sender_chat and message.sender_chat.id == message.chat.id):
        return await message.reply("نمی‌تونم sender رو شناسایی کنم.")
    
    # message.reply_to_message: پیام ریپلای‌شده (از_user.id هدف).
    if not message.reply_to_message or not message.reply_to_message.from_user:
        return await message.reply("روی پیام کاربر موردنظر ریپلای کن.")
    
    try:
        # client.ban_chat_member: کاربر رو از گروه بن می‌کنه.
        await client.ban_chat_member(message.chat.id, message.reply_to_message.from_user.id)
        await message.reply("کاربر اخراج شد!")
    except Exception as e:
        await message.reply(f"خطا: {e}")

# filter_spam: هندلر برای اسپم (filters.text & filters.group در دکوراتور اصلی).
async def filter_spam(client, message):
    # any(...): چک کلمات ممنوعه در lower(text). message.entities: entityها (لینک/بولد).
    if any(word in message.text.lower() for word in BANNED_WORDS) or message.entities:
        await message.delete()  # message.delete: پیام رو حذف می‌کنه.
        await client.send_message(message.chat.id, "پیام اسپم پاک شد!")  # send_message: هشدار به چت.