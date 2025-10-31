# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("shop_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")
PRODUCTS = {  # dict: محصولات با pid به عنوان کلید، dict جزئیات (name/price).
    "p1": {"name": "کتاب پایتون", "price": 100000},
    "p2": {"name": "دوره برنامه‌نویسی", "price": 500000}
}

# @app.on_message: هندلر. filters.command("products"): فقط /products.
@app.on_message(filters.command("products"))
async def show_products(client, message):
    # list comprehension: buttons رو از PRODUCTS می‌سازه (هر دکمه با نام/قیمت، callback_data="add_{pid}").
    buttons = [
        [InlineKeyboardButton(f"{p['name']} ({p['price']} تومان)", callback_data=f"add_{pid}")]
        for pid, p in PRODUCTS.items()
    ]
    # InlineKeyboardMarkup: کیبورد از لیست ردیف‌ها (هر ردیف یک دکمه).
    await message.reply("محصولات ما:", reply_markup=InlineKeyboardMarkup(buttons))  # reply_markup: کیبورد اضافه می‌کنه.

app.run()  # ربات رو استارت می‌زنه (polling).