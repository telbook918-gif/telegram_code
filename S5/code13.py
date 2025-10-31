# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها (پایه برای فیلترهای سفارشی).
from pyrogram import Client, filters

# Client: ربات رو می‌سازه (فقط bot_token از BotFather، api_id/hash اختیاری).
app = Client("my_bot",  api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890",bot_token="243536:1223-y48df9whsdf6")
PASSWORD = "secret123"  # رمز ثابت (در تولید، امن‌تر کن).
authorized_users = set()  # set: مجموعه منحصربه‌فرد برای آیدی‌های مجاز (سریع چک in).

# class AuthorizedUserFilter: فیلتر سفارشی ارث از filters.Filter (برای چک کاربران مجاز).
class AuthorizedUserFilter(filters.Filter):
    def __init__(self, authorized_set):
        self.authorized_set = authorized_set  # set رو ذخیره می‌کنه.

    # __call__: متد async فیلتر (فراخوانی می‌شه؛ True اگر مجاز، False اگر نه).
    async def __call__(self, _, message):
        # message.from_user.id: آیدی فرستنده (اگر in set باشه، True).
        if message.from_user and message.from_user.id in self.authorized_set:
            return True
        return False

# auth_filter: instance فیلتر با set مجاز.
auth_filter = AuthorizedUserFilter(authorized_users)

# @app.on_message: هندلر. filters.command("login"): فقط /login.
@app.on_message(filters.command("login"))
async def login(client, message):
    # message.text.split(): رشته رو با فضای خالی به لیست تقسیم می‌کنه (parts[1]: رمز واردی).
    parts = message.text.split()
    if len(parts) == 2 and parts[1] == PASSWORD:  # چک فرمت و رمز.
        # set.add: آیدی رو به مجموعه اضافه می‌کنه (unique).
        authorized_users.add(message.from_user.id)
        await message.reply("ورود موفق! حالا می‌تونی از دستورات ویژه استفاده کنی.")
    else:
        await message.reply("رمز اشتباهه یا وارد نشده! برای ورود، از این فرمت استفاده کن:\n`/login secret123`\n(رمز رو جایگزین secret123 کن.)")

# @app.on_message: هندلر. filters.command("secret") & auth_filter: /secret فقط از کاربران مجاز (& AND).
@app.on_message(filters.command("secret") & auth_filter)
async def secret_command(client, message):
    await message.reply("این یه پیام مخفیه! فقط کاربرای تأییدشده می‌بینن.")

app.run()  # ربات رو استارت می‌زنه (polling).