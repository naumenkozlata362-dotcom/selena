https://t.me/sumerki_cosplay_botstart=anon

import telebot
from telebot import types

TOKEN = "8463442758:AAFuWCPf4FGnD8EC8Enbpp-j8-TQlZTr_CM"
OWNER_ID = 8039418622

bot = telebot.TeleBot(TOKEN)

# Хранилище последних анонимок
last_messages = {}

# ===== СТАРТ =====
@bot.message_handler(commands=["start"])
def start(message):
    args = message.text.split()

    if len(args) > 1 and args[1] == "anon":
        bot.send_message(
            message.chat.id,
            "🌙 Привет, я Селен.\n\n"
            "Ты можешь написать мне сообщение полностью анонимно 💌\n"
            "Я не узнаю, кто ты.\n\n"
            "✍️ Просто напиши сообщение ниже."
        )
        bot.register_next_step_handler(message, send_anon)
    else:
        bot.send_message(
            message.chat.id,
            "✨ Это бот анонимных сообщений Селен.\n\n"
            "Чтобы написать мне анонимно — используй специальную ссылку 💌"
        )

# ===== ОТПРАВКА АНОНИМКИ =====
def send_anon(message):
    if not message.text:
        bot.send_message(message.chat.id, "❌ Можно отправлять только текст.")
        return

    sent = bot.send_message(
        OWNER_ID,
        f"📩 Анонимное сообщение:\n\n{message.text}\n\n"
        "↩️ Ответь на это сообщение, чтобы ответить анониму."
    )

    last_messages[sent.message_id] = message.chat.id

    bot.send_message(
        message.chat.id,
        "💖 Сообщение отправлено!\n"
        "Спасибо, что написал(а) 🌸"
    )

# ===== ОТВЕТ ВЛАДЕЛЬЦА =====
@bot.message_handler(func=lambda m: m.reply_to_message is not None and m.chat.id == OWNER_ID)
def reply_to_anon(message):
    reply_id = message.reply_to_message.message_id

    if reply_id in last_messages:
        anon_chat = last_messages[reply_id]

        bot.send_message(
            anon_chat,
            f"🌙 Ответ от Селен:\n\n{message.text}"
        )

        bot.send_message(
            OWNER_ID,
            "✅ Ответ отправлен анонимно."
        )

bot.infinity_polling()
