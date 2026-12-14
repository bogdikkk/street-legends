import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

# ==============================
# STREET LEGENDS BOT
# ==============================

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)


WELCOME_TEXT = """
🏁 STREET LEGENDS

Добро пожаловать в мир уличных гонок!

Здесь ты создаёшь собственную автомобильную легенду.

🚘 Собирай культовые автомобили.
⚙️ Улучшай двигатель и характеристики.
🏆 Участвуй в гонках.
💎 Расширяй свою коллекцию.

Твой путь начинается с первого автомобиля.

RACE • UPGRADE • WIN
"""


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    keyboard = []

    if WEBAPP_URL:
        keyboard.append([
            InlineKeyboardButton(
                text="🏁 ИГРАТЬ",
                web_app=WebAppInfo(url=WEBAPP_URL),
            )
        ])

    keyboard.append([
        InlineKeyboardButton(
            text="📢 О проекте",
            callback_data="about",
        )
    ])

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
    )


async def about(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    await update.message.reply_text(
        "🏁 STREET LEGENDS\n\n"
        "Собирай автомобили, улучшай их "
        "и становись легендой улиц.\n\n"
        "RACE • UPGRADE • WIN"
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    query = update.callback_query

    await query.answer()

    if query.data == "about":
        await query.message.reply_text(
            "STREET LEGENDS — автомобильная игра "
            "с гаражом, тюнингом и гонками."
        )


def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "Не задан BOT_TOKEN в переменных окружения."
        )

    application = (
        Application.builder()
        .token(BOT_TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        CommandHandler("about", about)
    )

    application.add_handler(
        __import__(
            "telegram.ext",
            fromlist=["CallbackQueryHandler"]
        ).CallbackQueryHandler(button_handler)
    )

    logger.info("STREET LEGENDS BOT запущен.")

    application.run_polling(
        allowed_updates=Update.ALL_TYPES
    )


if __name__ == "__main__":
    main()
