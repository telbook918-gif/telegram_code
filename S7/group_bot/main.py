# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# config: BOT_TOKEN/API_HASH/API_ID از فایل config (تنظیمات API).
from config import BOT_TOKEN, API_HASH, API_ID
# handlers: توابع welcome/ban_user/filter_spam از فایل handlers (هندلرهای سفارشی).
from handlers import welcome, ban_user, filter_spam

# Client: ربات رو می‌سازه (api_id/hash از my.telegram.org، bot_token از BotFather واقعی بذار).
app = Client("group_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# app.on_message: هندلر. filters.new_chat_members & filters.group: اعضا جدید در گروه‌ها (& AND). (welcome: تابع سفارشی).
app.on_message(filters.new_chat_members & filters.group)(welcome)

# app.on_message: filters.command("ban") & filters.group: /ban در گروه‌ها. (ban_user: تابع سفارشی).
app.on_message(filters.command("ban") & filters.group)(ban_user)

# app.on_message: filters.text & filters.group: متن در گروه‌ها. (filter_spam: تابع سفارشی).
app.on_message(filters.text & filters.group)(filter_spam)

app.run()  # ربات رو استارت می‌زنه (polling).