
import os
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
WEBAPP_URL = os.getenv("WEBAPP_URL", "")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

def main_menu():
    keyboard = [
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
            InlineKeyboardButton("💻 ابزار کدنویسی", callback_data="code")
        ]
    ]

    if WEBAPP_URL:
        keyboard.insert(
            0,
            [InlineKeyboardButton(
                "✨ ورود به GENIE AI",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )]
        )

    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✨ به GENIE AI خوش آمدی!\n\n"
        "دستیار هوشمند همه‌کاره تو آماده است.\n"
        "از منوی زیر یک ابزار انتخاب کن:",
        reply_markup=main_menu()
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "راهنمای GENIE AI\n\n"
        "/start - منوی اصلی\n"
        "/help - راهنما\n"
        "برای استفاده از ابزارها از منوی اصلی کمک بگیر."
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "ai": "🤖 بخش هوش مصنوعی به‌زودی فعال می‌شود.",
        "search": "🔎 بخش جستجوی آنلاین به‌زودی فعال می‌شود.",
        "convert": "📁 بخش تبدیل فایل به‌زودی فعال می‌شود.",
        "translate": "🌐 بخش ترجمه به‌زودی فعال می‌شود.",
        "analyze": "🧠 بخش تحلیل فایل به‌زودی فعال می‌شود.",
        "code": "💻 بخش کدنویسی به‌زودی فعال می‌شود."
    }

    await query.message.reply_text(
        messages.get(query.data, "این قابلیت هنوز فعال نشده است.")
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "پیامت دریافت شد! ✨\n"
        "سیستم هوش مصنوعی در مرحله اتصال قرار دارد."
    )

def build_app():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    return app

if __name__ == "__main__":
    build_app().run_polling()
