# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# wikipediaapi: کتابخانه برای دسترسی به API ویکی‌پدیا (جستجو/خلاصه صفحات).
import wikipediaapi

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# wiki.page: instance Wikipedia با زبان 'fa' (فارسی)، user_agent (برای شناسایی ربات؛ ایمیل واقعی بذار).
wiki = wikipediaapi.Wikipedia(language='fa', user_agent='TelegramSearchBot/1.0 (your-email@example.com)')

# @app.on_message: هندلر. filters.command("search"): فقط /search.
@app.on_message(filters.command("search"))
async def search_wiki(client, message):
    # message.text.split(): متن رو به لیست کلمات تقسیم می‌کنه (split()[1:]: query بدون /search).
    if len(message.text.split()) < 2:
        await message.reply("یه کلمه برای جستجو بنویس! مثال: /search پایتون")
        return
    query = " ".join(message.text.split()[1:])
    # wiki.page: صفحه ویکی رو با query می‌گیره (Page object برمی‌گردونه).
    page = wiki.page(query)
    if page.exists():  # page.exists(): True اگر صفحه وجود داشته باشه.
        # page.summary: خلاصه متن صفحه ([:400] + "...": کوتاه کردن به 400 کاراکتر).
        summary = page.summary[:400] + "..." if len(page.summary) > 400 else page.summary
        # page.title/fullurl: عنوان و لینک کامل صفحه.
        await message.reply(f"**{page.title}**\n{summary}\nلینک: {page.fullurl}")
    else:
        await message.reply(f"متأسفم! چیزی درباره '{query}' پیدا نشد.")

app.run()  # ربات رو استارت می‌زنه (polling).