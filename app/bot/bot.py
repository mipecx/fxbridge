import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from dotenv import load_dotenv
from app.exchanges.bybit import get_rub_per_usdt
from app.exchanges.bitkub import get_thb_per_usdt
from app.services.arbitrage import calc_rub_to_thb

MAIN_KEYBOARD = ReplyKeyboardMarkup(
    [
        ["💱 Рассчитать курс"]
    ],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет 👋\n"
        "Выбери действие 👇",
        reply_markup=MAIN_KEYBOARD
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "💱 Рассчитать курс":
        context.user_data["state"] = "WAIT_RUB"
        await update.message.reply_text("Введи сумму в рублях:")

    elif context.user_data.get("state") == "WAIT_RUB":
        try:
            rub = float(text.replace(" ", ""))
        except ValueError:
            await update.message.reply_text("Введи число, например: 100000")
            return

        context.user_data["state"] = None

        rub_per_usdt = get_rub_per_usdt()
        thb_per_usdt = get_thb_per_usdt()
        thb = calc_rub_to_thb(rub)

        await update.message.reply_text(
            f"{rub:,.0f} RUB ≈ {thb:,.0f} THB\n\n"
            f"Bybit: {rub_per_usdt:.2f} RUB/USDT\n"
            f"Bitkub: {thb_per_usdt:.2f} THB/USDT\n\n"
            "Комиссии учтены:\n"
            "– 1 USDT\n"
            "– 20 THB"
        )

load_dotenv()
application = Application.builder().token(os.getenv("TELEGRAM_BOT_API")).build()
application.add_handler(CommandHandler("start", start))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
application.run_polling(allowed_updates=Update.ALL_TYPES)
