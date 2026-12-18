
import os
import json
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardRemove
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
            InlineKeyboardButton("💻 کدنویسی", callback_data="code")
        ],
        [
            InlineKeyboardButton("🎨 ابزار تصویر", callback_data="image"),
            InlineKeyboardButton("🔳 ساخت QR", callback_data="qr")
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "✨ به GENIE AI خوش آمدی!\n\n"
        "دستیار هوشمند همه‌کاره تو آماده است.\n"
        "یکی از ابزارهای زیر رو انتخاب کن:",
        reply_markup=ReplyKeyboardRemove()
    )

    await update.effective_message.reply_text(
        "🌟 منوی اصلی GENIE AI",
        reply_markup=main_menu()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "📚 راهنمای GENIE AI\n\n"
        "/start - منوی اصلی\n"
        "/help - راهنما"
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    action = query.data

    if action == "menu":
        await query.message.reply_text(
            "🌟 منوی اصلی GENIE AI",
            reply_markup=main_menu()
        )
        return

    name = TOOLS.get(action)

    if name:
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="menu")]
        ])

        await query.message.reply_text(
            f"✨ بخش {name} انتخاب شد.\n\n"
            "این ابزار هنوز به موتور پردازش متصل نشده است.",
            reply_markup=keyboard
        )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "💬 پیامت دریافت شد!\n\n"
        "برای انتخاب ابزار از منوی اصلی استفاده کن.\n"
        "دستور /start رو بفرست."
    )


async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "📁 فایل دریافت شد!\n"
        "پردازش فایل در مرحله بعد فعال می‌شود."
    )


def build_app():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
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
