
import os
import json
import logging

from telegram import (
    Update,
    KeyboardButton,
    ReplyKeyboardMarkup,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

TOOLS = {
    "ai": "🤖 هوش مصنوعی",
    "search": "🔎 جستجوی آنلاین",
    "convert": "📁 تبدیل فایل",
    "translate": "🌐 مترجم هوشمند",
    "analyze": "🧠 تحلیل فایل",
    "code": "💻 کدنویسی",
    "image": "🎨 ابزار تصویر",
    "qr": "🔳 ساخت QR Code"
}


def main_menu():
    keyboard = []

    if WEBAPP_URL:
        keyboard.append([
            KeyboardButton(
                "✨ ورود به GENIE AI",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ])

    keyboard.extend([
        [KeyboardButton("🤖 هوش مصنوعی"),
         KeyboardButton("🔎 جستجوی آنلاین")],
        [KeyboardButton("📁 تبدیل فایل"),
         KeyboardButton("🌐 ترجمه")],
        [KeyboardButton("🧠 تحلیل فایل"),
         KeyboardButton("💻 کدنویسی")],
        [KeyboardButton("🎨 تصویر"),
         KeyboardButton("🔳 QR Code")]
    ])

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        is_persistent=True
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "✨ به GENIE AI خوش آمدی!\n\n"
        "برای ورود به محیط اصلی، دکمه زیر رو بزن:",
        reply_markup=main_menu()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "📚 راهنمای GENIE AI\n\n"
        "/start - منوی اصلی\n"
        "/help - راهنما"
    )


async def handle_web_app_data(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.effective_message

    try:
        data = json.loads(message.web_app_data.data)
        action = data.get("action", "unknown")
        name = TOOLS.get(action, "ابزار ناشناخته")

        await message.reply_text(
            f"✅ درخواستت دریافت شد!\n\n"
            f"ابزار انتخاب‌شده: {name}\n"
            "اتصال مینی‌اپ به ربات موفق بود."
        )

    except (ValueError, TypeError, AttributeError):
        await message.reply_text("⚠️ اطلاعات ارسالی معتبر نیست.")


async def handle_menu_text(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    text = update.effective_message.text

    reverse_tools = {v: k for k, v in TOOLS.items()}
    action = reverse_tools.get(text)

    if action:
        await update.effective_message.reply_text(
            f"✨ بخش {TOOLS[action]} انتخاب شد.\n"
            "برای استفاده از محیط اصلی، وارد GENIE AI شو."
        )


async def handle_text(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.effective_message.reply_text(
        "💬 پیامت دریافت شد!\n"
        "دستیار هوشمند GENIE در حال اتصال است."
    )


async def handle_file(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.effective_message.reply_text(
        "📁 فایلت دریافت شد!\n"
        "پردازش فایل در مرحله آماده‌سازی است."
    )


def build_app():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    app.add_handler(
        MessageHandler(
            filters.StatusUpdate.WEB_APP_DATA,
            handle_web_app_data
        )
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_menu_text
        ),
        group=1
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_text
        ),
        group=2
    )

    app.add_handler(
        MessageHandler(
            filters.Document.ALL | filters.PHOTO,
            handle_file
        )
    )

    return app


if __name__ == "__main__":
    build_app().run_polling()
