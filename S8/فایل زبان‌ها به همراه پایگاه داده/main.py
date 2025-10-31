# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# i18n: برای ترجمه چندزبانه (load_path: مسیر فایل‌های ترجمه).
import i18n
# database: init_db/set_language/get_language (توابع سفارشی برای DB زبان کاربر).
from database import init_db, set_language, get_language

# i18n.load_path.append: مسیر "locales" رو به فایل‌های ترجمه اضافه می‌کنه.
i18n.load_path.append("locales")
# i18n.set: فرمت فایل ({locale}.{format}: مثل fa.json)، locale پیش‌فرض "fa"، fallback "en".
i18n.set('filename_format', '{locale}.{format}')
i18n.set("locale", "fa")
i18n.set("fallback", "en")

# Client: ربات رو می‌سازه. api_id/hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("multilang_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")
init_db()  # جدول DB رو اولیه‌سازی می‌کنه (برای ذخیره زبان).

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    user_id = message.from_user.id
    user_lang = get_language(user_id) or "fa"  # get_language: زبان کاربر از DB یا "fa".
    i18n.set("locale", user_lang)  # i18n.set: locale رو تنظیم می‌کنه.
    name = message.from_user.first_name or "کاربر"
    # i18n.t: متن "welcome" رو ترجمه می‌کنه (name: پارامتر جایگذاری).
    await message.reply(
        i18n.t("welcome", name=name),
        # reply_markup: کیبورد اضافه می‌کنه. InlineKeyboardMarkup: از ردیف‌های دکمه می‌سازه.
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("English", callback_data="lang_en"), 
             InlineKeyboardButton("فارسی", callback_data="lang_fa")]
        ])
    )

# @app.on_callback_query: هندلر. filters.regex(r"lang_(en|fa)"): callback با الگوی lang_en/fa (regex).
@app.on_callback_query(filters.regex(r"lang_(en|fa)"))
async def handle_language(client, callback_query):
    user_id = callback_query.from_user.id
    lang = callback_query.data.split("_")[1]  # split: استخراج lang.
    set_language(user_id, lang)  # set_language: زبان رو در DB ذخیره می‌کنه.
    i18n.set("locale", lang)
    # callback_query.message.edit_text: متن پیام رو ویرایش می‌کنه (i18n.t: ترجمه "language_changed").
    await callback_query.message.edit_text(i18n.t("language_changed"))
    await callback_query.answer()  # answer: loading رو می‌بنده.

app.run()  # ربات رو استارت می‌زنه (polling).