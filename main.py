import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID"))

logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Здравствуйте 🌿\n\n"
        "Это приватный диалог Артели «Что хочет женщина?».\n\n"
        "Опишите, пожалуйста, ситуацию в свободной форме.\n"
        "Можно прикрепить фото или видео.\n\n"
        "Я всё получу и отвечу лично."
    )


async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    header = (
        "📩 Новое обращение\n\n"
        f"👤 Имя: {user.full_name}\n"
        f"🆔 ID: {user.id}\n"
        f"🔗 Username: @{user.username if user.username else 'нет'}\n\n"
    )

    # если текст
    if update.message.text:
        await context.bot.send_message(
            chat_id=ADMIN_CHAT_ID,
            text=header + "💬 Сообщение:\n" + update.message.text
        )

    # если фото
    if update.message.photo:
        photo = update.message.photo[-1]
        caption = header + "🖼 Фото"
        if update.message.caption:
            caption += "\n\n" + update.message.caption

        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=photo.file_id,
            caption=caption
        )

    # если видео
    if update.message.video:
        caption = header + "🎥 Видео"
        if update.message.caption:
            caption += "\n\n" + update.message.caption

        await context.bot.send_video(
            chat_id=ADMIN_CHAT_ID,
            video=update.message.video.file_id,
            caption=caption
        )


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL, forward_to_admin))

    app.run_polling()


if __name__ == "__main__":
    main()
