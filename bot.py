
import os
import json
import logging

from telegram import (
    Update,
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
    "code": "💻 دستیار برنامه‌نویسی",
    "image": "🎨 ابزار تصویر",
    "qr": "🔳 ساخت QR Code"
}


def main_menu():
    keyboard = []

    if WEBAPP_URL:
        keyboard.append([
            InlineKeyboardButton(
                "✨ ورود به GENIE AI",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ])

    keyboard.extend([
        [
            InlineKeyboardButton("🤖 هوش مصنوعی", callback_data="ai"),
            InlineKeyboardButton("🔎 جستجوی آنلاین", callback_data="search")
        ],
        [
            InlineKeyboardButton("📁 تبدیل فایل", callback_data="convert"),
            InlineKeyboardButton("🌐 ترجمه", callback_data="translate")
        ],
        [
            InlineKeyboardButton("🧠 تحلیل فایل", callback_data="analyze"),
            InlineKeyboardButton("💻 کدنویسی", callback_data="code")
        ],
        [
            InlineKeyboardButton("🎨 تصویر", callback_data="image"),
            InlineKeyboardButton("🔳 QR Code", callback_data="qr")
        ]
    ])

    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "✨ به GENIE AI خوش آمدی!\n\n"
        "دستیار هوشمند همه‌کاره تو آماده است.\n"
        "یکی از ابزارها رو انتخاب کن:",
        reply_markup=main_menu()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "📚 راهنمای GENIE AI\n\n"
        "/start - منوی اصلی\n"
        "/help - راهنما\n"
        "برای استفاده از امکانات از منوی اصلی کمک بگیر."
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    name = TOOLS.get(query.data)

    if name:
        await query.message.reply_text(
            f"✨ بخش {name} انتخاب شد.\n"
            "این قابلیت در حال آماده‌سازی است."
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
            "به‌زودی این قابلیت فعال می‌شود."
        )

    except (ValueError, TypeError, AttributeError):
        await message.reply_text(
            "⚠️ اطلاعات ارسالی معتبر نیست."
        )


async def handle_text(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.effective_message.reply_text(
        "💬 پیامت دریافت شد!\n\n"
        "هوش مصنوعی GENIE در مرحله اتصال قرار دارد."
    )


async def handle_file(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.effective_message.reply_text(
        "📁 فایلت دریافت شد!\n"
        "سیستم پردازش فایل به‌زودی فعال می‌شود."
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

    app.add_handler(CallbackQueryHandler(buttons))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_text
        )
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
