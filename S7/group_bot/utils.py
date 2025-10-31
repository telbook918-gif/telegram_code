# ایمپورت pyrogram: Client برای کلاینت ربات (ارتباط با تلگرام).
from pyrogram import Client

# is_admin: چک async آیا کاربر ادمین/سازنده گروهه.
async def is_admin(client, chat_id, user_id):
    # client.get_chat_member: وضعیت عضو رو برمی‌گردونه (ChatMember object با status مثل "creator"/"administrator").
    user_status = await client.get_chat_member(chat_id, user_id)
    return user_status.status in ["creator", "administrator"]  # چک status (True/False).

# log_action: لاگ async اقدام کاربر با ارسال پیام.
async def log_action(client, chat_id, action, user_id):
    # client.send_message: پیام رو به chat_id ارسال می‌کنه (f-string: فرمت متن با متغیرها).
    await client.send_message(chat_id, f"اقدام: {action} توسط کاربر {user_id}")