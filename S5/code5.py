# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# os: برای مدیریت دایرکتوری‌ها.
import os

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")

# @app.on_message: هندلر. filters.photo | filters.video: عکس یا ویدیو (| عملگر OR).
@app.on_message(filters.photo | filters.video)
async def organized_backup(client, message):
    # media: استخراج شیء رسانه (اولویت photo > video).
    media = message.photo or message.video
    # chat_id: تبدیل آیدی چت به string و حذف "-100" (برای supergroupها، نام پوشه تمیز).
    chat_id = str(message.chat.id).replace("-100", "")
    # os.makedirs: دایرکتوری "backup/{chat_id}" رو می‌سازه (exist_ok=True: اگر باشه، OK).
    os.makedirs(f"backup/{chat_id}", exist_ok=True)
    
    # نام فایل سفارشی بر اساس نوع و آیدی‌ها.
    if message.photo:
        file_name = f"{chat_id}_{message.id}.jpg"
    else:  # video
        file_name = f"{chat_id}_{message.id}.mp4"
    
    # client.download_media: رسانه رو دانلود و به مسیر ذخیره می‌کنه (path برمی‌گردونه).
    file_path = await client.download_media(media.file_id, file_name=f"backup/{chat_id}/{file_name}")
    # message.forward("me"): رسانه رو به Saved Messages فوروارد می‌کنه.
    await message.forward("me")
    await message.reply(f"رسانه تو پوشه {chat_id} و پیام‌های ذخیره‌شده بکاپ شد!")  # reply: تأیید به کاربر.

app.run()  # self-bot رو استارت می‌زنه (polling).