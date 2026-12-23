
import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from bale import (
    Bot,
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

load_dotenv()

TOKEN = os.getenv("BALE_BOT_TOKEN")

if not TOKEN:
    raise ValueError("Token not found in .env")

# زمان شروع برنامه؛ پیام‌های قدیمی نادیده گرفته می‌شوند
START_TIME = datetime.now(timezone.utc)

bot = Bot(token=TOKEN)


def main_menu():
    keyboard = InlineKeyboardMarkup()

    keyboard.add(
        InlineKeyboardButton(
            text="👤 درباره رابین",
            callback_data="about"
        ),
        row=1
    )

    keyboard.add(
        InlineKeyboardButton(
            text="🛠 خدمات ما",
            callback_data="services"
        ),
        row=2
    )

    keyboard.add(
        InlineKeyboardButton(
            text="📞 ارتباط با ما",
            callback_data="contact"
        ),
        row=3
    )

    keyboard.add(
        InlineKeyboardButton(
            text="ℹ️ راهنما",
            callback_data="help"
        ),
        row=4
    )

    return keyboard


@bot.event
async def on_ready():
    print("ROBIN AI is online!")


@bot.event
async def on_message(message: Message):

    # جلوگیری از پاسخ به پیام‌های قبل از اجرای برنامه
    if message.date.timestamp() < START_TIME.timestamp():
        return

    text = (message.content or "").strip()

    if text == "/start":

        await message.reply(
            "سلام! 👋\n\n"
            "به ROBIN AI خوش اومدی. 🤖\n"
            "از منوی زیر یکی از گزینه‌ها رو انتخاب کن:",
            components=main_menu()
        )

    elif text == "/help":
        await message.reply(
            "برای استفاده از امکانات رابین، دستور /start رو بزن."
        )


@bot.event
async def on_callback(callback: CallbackQuery):

    if callback.data == "about":
        response = (
            "👤 درباره ROBIN\n\n"
            "ما در رابین به دنبال ارائه خدمات "
            "هوشمند و کاربردی هستیم."
        )

    elif callback.data == "services":
        response = (
            "🛠 خدمات رابین\n\n"
            "بخش خدمات ما در حال توسعه است."
        )

    elif callback.data == "contact":
        response = (
            "📞 ارتباط با رابین\n\n"
            "به‌زودی راه‌های ارتباطی ما در این بخش قرار می‌گیرند."
        )

    elif callback.data == "help":
        response = (
            "ℹ️ راهنمای ROBIN AI\n\n"
            "برای باز کردن منوی اصلی دستور /start رو ارسال کن."
        )

    else:
        return

    await callback.message.reply(response)


print("Starting ROBIN AI...")
bot.run()
