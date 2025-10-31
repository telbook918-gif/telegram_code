# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# apscheduler: BackgroundScheduler برای زمان‌بندی jobها در پس‌زمینه (غیربلاک).
from apscheduler.schedulers.background import BackgroundScheduler

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_account", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")
# scheduler: شیء scheduler برای add_job و start (thread-safe).
scheduler = BackgroundScheduler()

# morning_reminder: job برای پیام صبحگاهی به Saved Messages ("me").
def morning_reminder():
    tasks = "- ورزش صبحگاهی\n- مطالعه 30 دقیقه\n- تماس با دوستا"
    # app.send_message: پیام رو به chat_id ("me") ارسال می‌کنه.
    app.send_message("me", f"صبح بخیر! کارای امروز:\n{tasks}")

# evening_check: job برای پیام عصرگاهی به "me".
def evening_check():
    app.send_message("me", "عصر بخیر! کدوم کارای امروز رو انجام دادی؟")

# scheduler.add_job: job رو اضافه می‌کنه (trigger "cron": ساعات خاص، hour=8/minute=0 برای 8 صبح).
scheduler.add_job(morning_reminder, "cron", hour=8, minute=0)
scheduler.add_job(evening_check, "cron", hour=18, minute=0)
scheduler.start()  # scheduler رو شروع می‌کنه (پس‌زمینه).

# @app.on_message: هندلر. filters.command("start"): فقط /start (توجه: تابع async نیست، باید async def باشه و await reply).
@app.on_message(filters.command("start"))
def start(client, message):
    # message.reply: پاسخ به چت (باید await باشه).
    message.reply("یادآوری‌های روزانه فعال شدن! صبح 8 و عصر 6.")

app.run()  # self-bot رو استارت می‌زنه (polling).