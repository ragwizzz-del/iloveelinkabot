
import os
import asyncio
import threading

from flask import Flask, render_template
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
PUBLIC_URL = os.getenv("PUBLIC_URL", "").rstrip("/")

web = Flask(__name__)


@web.get("/")
def index():
    return render_template("index.html")


async def send_love_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    if not PUBLIC_URL:
        await update.message.reply_text("Сайт пока не настроен 🤍")
        return

    keyboard = [[
        InlineKeyboardButton("ОТКРЫТЬ 💗", url=PUBLIC_URL)
    ]]

    await update.message.reply_text(
        "кое-что важное 🤍\n\n"
        "Я приготовил для тебя кое-что особенное...",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_love_message(update, context)


def run_bot():
    if not BOT_TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))

    application.add_handler(
        MessageHandler(
            filters.TEXT & filters.Regex(r"^\.ялюблютебя$"),
            send_love_message
        )
    )

    application.run_polling(stop_signals=None)


if __name__ == "__main__":
    threading.Thread(
        target=run_bot,
        daemon=True
    ).start()

    port = int(os.getenv("PORT", "10000"))
    web.run(host="0.0.0.0", port=port)
