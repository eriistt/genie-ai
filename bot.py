
"""
GENIE AI - Telegram Assistant
Version 0.1
"""
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler,
    CallbackQueryHandler, MessageHandler,
    ContextTypes, filters
)

TOKEN = os.getenv("BOT_TOKEN", "")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("GENIE")

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🧠 گفتگوی هوشمند", callback_data="chat")],
        [
            InlineKeyboardButton("📁 تبدیل فایل", callback_data="files"),
            InlineKeyboardButton("🎨 ابزار تصویر", callback_data="image")
        ],
        [
            InlineKeyboardButton("🌐 جستجوی آنلاین", callback_data="search"),
            InlineKeyboardButton("🌍 مترجم", callback_data="translate")
        ],
        [
            InlineKeyboardButton("📊 Excel", callback_data="excel"),
            InlineKeyboardButton("📕 PDF", callback_data="pdf")
        ],
        [InlineKeyboardButton("ℹ️ راهنما", callback_data="help")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name if user else "دوست من"

    await update.message.reply_text(
        f"سلام {name}! 🧞‍♂️\n\n"
        "به GENIE AI خوش اومدی.\n"
        "دستیار هوشمند چندمنظوره تو آماده توسعه است.\n\n"
        "یکی از بخش‌های زیر رو انتخاب کن:",
        reply_markup=main_menu()
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "GENIE AI | راهنمای ربات\n\n"
        "/start - منوی اصلی\n"
        "/help - راهنما\n\n"
        "امکانات هوش مصنوعی و تبدیل فایل در مراحل بعد متصل می‌شوند."
    )

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    sections = {
        "chat": "🧠 بخش گفتگوی هوشمند\nاتصال موتور هوش مصنوعی در مرحله بعد انجام می‌شود.",
        "files": "📁 مرکز تبدیل فایل\nPDF، Word، Excel و تصاویر در برنامه توسعه قرار دارند.",
        "image": "🎨 ابزار تصویر\nپردازش تصویر در نسخه بعد اضافه می‌شود.",
        "search": "🌐 جستجوی آنلاین\nموتور جستجو در مرحله بعد متصل می‌شود.",
        "translate": "🌍 مترجم هوشمند\nاتصال سرویس ترجمه در مرحله بعد انجام می‌شود.",
        "excel": "📊 ابزار Excel\nتبدیل و پردازش فایل‌های جدولی در مرحله بعد.",
        "pdf": "📕 ابزار PDF\nتبدیل و مدیریت PDF در مرحله بعد.",
        "help": "ℹ️ برای شروع /start را بفرست."
    }

    text = sections.get(query.data, "این بخش در دست توسعه است.")
    await query.message.reply_text(text, reply_markup=main_menu())

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "پیامت رو دریافت کردم! ✨\n\n"
        "مغز هوش مصنوعی GENIE هنوز متصل نشده است."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است.")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(menu_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("GENIE AI is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
