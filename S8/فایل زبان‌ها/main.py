# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# i18n: کتابخانه برای ترجمه چندزبانه (load_path: مسیر فایل‌های ترجمه).
import i18n

# i18n.load_path.append: مسیر "locales" رو به لیست بارگذاری فایل‌های ترجمه اضافه می‌کنه.
i18n.load_path.append("locales")
# i18n.set: فرمت فایل ترجمه ({locale}.{format}: مثل fa.json)، locale پیش‌فرض "fa"، fallback "en".
i18n.set('filename_format', '{locale}.{format}')
i18n.set("locale", "fa")
i18n.set("fallback", "en")

user_langs = {}  # dict: ذخیره زبان هر کاربر (user_id: lang).

# Client: ربات رو می‌سازه. api_id/hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("simple_multilang_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    user_id = message.from_user.id
    user_lang = user_langs.get(user_id, "fa")  # get: زبان کاربر یا پیش‌فرض "fa".
    i18n.set("locale", user_lang)  # i18n.set: locale رو برای ترجمه تنظیم می‌کنه.
    name = message.from_user.first_name or "کاربر"
    # i18n.t: متن "welcome" رو ترجمه می‌کنه (name: پارامتر برای جایگذاری).
    await message.reply(
        i18n.t("welcome", name=name),
        # reply_markup: کیبورد اینلاین اضافه می‌کنه. InlineKeyboardMarkup: از ردیف‌های دکمه می‌سازه.
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("English", callback_data="lang_en"), 
             InlineKeyboardButton("فارسی", callback_data="lang_fa")]
        ])
    )

# @app.on_callback_query: هندلر. filters.regex(r"lang_(en|fa)"): فقط callback با الگوی lang_en/fa (regex matching).
@app.on_callback_query(filters.regex(r"lang_(en|fa)"))
async def handle_language(client, callback_query):
    user_id = callback_query.from_user.id
    lang = callback_query.data.split("_")[1]  # split: استخراج lang از "lang_en".
    user_langs[user_id] = lang  # ذخیره زبان کاربر در dict.
    i18n.set("locale", lang)
    # callback_query.message.edit_text: متن پیام رو ویرایش می‌کنه (i18n.t: ترجمه "language_changed").
    await callback_query.message.edit_text(i18n.t("language_changed"))
    await callback_query.answer()  # answer: loading رو می‌بنده (پاپ‌آپ خالی).

app.run()  # ربات رو استارت می‌زنه (polling).