# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# apscheduler: BackgroundScheduler برای زمان‌بندی jobs در پس‌زمینه (غیربلاک).
from apscheduler.schedulers.background import BackgroundScheduler
# atexit: برای ثبت توابع cleanup موقع خروج برنامه (مثل shutdown).
import atexit

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")
# scheduler: شیء scheduler برای add_job و start (thread-safe).
scheduler = BackgroundScheduler()

active_chats = []  # لیست آیدی چت‌های فعال (برای ارسال یادآوری).

# send_reminder: job تابع برای ارسال پیام به چت‌های فعال.
def send_reminder():
    if not active_chats:
        return
    for chat_id in active_chats:
        try:
            # app.send_message: پیام رو به chat_id ارسال می‌کنه (بدون reply).
            app.send_message(chat_id, "یادآوری: وقت استراحته! یه چای بخور.")
        except Exception:  # Exception: هندل کلی خطاها (مثل flood یا invalid chat).
            pass

# shutdown_scheduler: scheduler رو خاموش می‌کنه (graceful shutdown).
def shutdown_scheduler():
    scheduler.shutdown()

# atexit.register: تابع shutdown رو موقع خروج برنامه (مثل Ctrl+C) فراخوانی می‌کنه.
atexit.register(shutdown_scheduler)

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    chat_id = message.chat.id  # message.chat.id: آیدی چت فعلی.
    if chat_id not in active_chats:
        active_chats.append(chat_id)  # append: چت رو به لیست اضافه می‌کنه.
    await message.reply("ربات شروع شد! یادآوری هر ساعت فعاله.")  # reply: پاسخ به چت.

# if __name__ == "__main__": فقط اگر مستقیم اجرا بشه، scheduler و app رو استارت می‌کنه.
if __name__ == "__main__":
    # scheduler.add_job: job رو اضافه می‌کنه (send_reminder هر 1 دقیقه، trigger interval).
    scheduler.add_job(send_reminder, "interval", minutes=1)
    scheduler.start()  # scheduler رو شروع می‌کنه (پس‌زمینه).
    try:
        app.run()  # ربات رو استارت می‌زنه (polling).
    except KeyboardInterrupt:  # KeyboardInterrupt: هندل Ctrl+C (توقف graceful).
        pass
    finally:
        app.stop()  # app رو متوقف می‌کنه (cleanup).