# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# wikipediaapi: برای دسترسی به API ویکی‌پدیا (جستجو/خلاصه صفحات).
import wikipediaapi

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("search_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# wiki.page: instance Wikipedia با زبان 'fa' (فارسی)، user_agent (ایمیل واقعی بذار).
wiki = wikipediaapi.Wikipedia(language='fa', user_agent='TelegramSearchBot/1.0 (your-email@example.com)')

# @app.on_message: هندلر. filters.command("search"): فقط /search.
@app.on_message(filters.command("search"))
async def search_wiki(client, message):
    # message.text.split(): متن رو به لیست کلمات تقسیم می‌کنه (split()[1:]: query بدون /search).
    if len(message.text.split()) < 2:
        await message.reply("یه کلمه بنویس! مثال: /search پایتون")
        return
    query = " ".join(message.text.split()[1:])
    # wiki.page: صفحه ویکی رو با query می‌گیره (Page object).
    page = wiki.page(query)
    if page.exists():  # page.exists(): True اگر صفحه وجود داشته باشه.
        # page.summary: خلاصه متن ([:400] + "...": کوتاه کردن).
        summary = page.summary[:400] + "..." if len(page.summary) > 400 else page.summary
        # InlineKeyboardMarkup: کیبورد از ردیف‌های دکمه می‌سازه. InlineKeyboardButton: دکمه با url/callback_data.
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("مشاهده مقاله کامل", url=page.fullurl)],  # url: لینک خارجی.
            [InlineKeyboardButton("جستجوی دوباره", callback_data="search_again")]  # callback_data: داده برگشتی.
        ])
        # page.title/fullurl: عنوان و لینک کامل.
        await message.reply(f"**{page.title}**\n{summary}", reply_markup=buttons)  # reply_markup: کیبورد اضافه می‌کنه.
    else:
        await message.reply(f"چیزی درباره '{query}' پیدا نشد.")

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین.
@app.on_callback_query()
async def handle_button(client, callback_query):
    # callback_query.data: داده callback (مثل "search_again").
    if callback_query.data == "search_again":
        # callback_query.message.reply: reply به پیام اصلی.
        await callback_query.message.reply("یه کلمه جدید بنویس! مثال: /search تلگرام")
    # callback_query.answer: loading رو می‌بنده (پاپ‌آپ خالی یا alert).
    await callback_query.answer()

app.run()  # ربات رو استارت می‌زنه (polling).