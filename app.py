import os
import random
from flask import Flask, request
import telebot

BOT_TOKEN = os.environ.get("BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")
app = Flask(__name__)

WELCOME = """Привет 🌿

Я — <b>Колесо спокойствия</b>, помощник учеников автошколы «4 Колеса».
Я помогу немного снизить тревогу перед вождением, занятием или экзаменом 🚗

Выбери, что сейчас ближе:

😰 Нервничаю
😟 Боюсь экзамена
🚗 Боюсь садиться за руль
🙂 Всё нормально

Важно: я не заменяю психолога или врача. Если тебе очень плохо или есть мысли навредить себе — сразу обратись к близкому человеку, врачу или в экстренную службу."""

SUPPORT = {
    "нерв": [
        "Понимаю 🌿\n\nПопробуй сейчас: вдох на 4 счета, выдох на 6. Повтори 3 раза. Тело постепенно поймёт, что опасности нет.",
        "Нервничать перед практикой — нормально. Это не значит, что ты не справишься. Это значит, что тебе важно 🚗"
    ],
    "экзам": [
        "Экзамен — это не проверка твоей ценности, а просто этап обучения 🌿\n\nСфокусируйся на одном действии: зеркало → поворотник → плавное движение.",
        "Перед экзаменом помогает короткий план: выспаться, приехать заранее, сделать 3 спокойных вдоха и не спорить с тревогой. Она пройдёт."
    ],
    "руль": [
        "Страх за рулём часто уменьшается через маленькие шаги 🚗\n\nСегодня цель не “идеально”, а “спокойно сделать один маленький шаг”.",
        "Ты не обязан/обязана сразу чувствовать уверенность. Уверенность приходит после практики, а не до неё 🌿"
    ],
    "норм": [
        "Отлично 🙂\n\nСохраняй спокойный темп. Хорошее вождение — это не спешка, а внимание и плавность.",
        "Класс! Пусть сегодняшняя практика будет спокойной и уверенной 🚗"
    ],
}

DEFAULT_REPLIES = [
    "Я рядом 🌿 Опиши чуть подробнее, что именно тревожит: экзамен, инструктор, дорога или ошибка?",
    "Понимаю. Давай на секунду замедлимся: сделай глубокий вдох, расслабь плечи и напиши одним словом, что чувствуешь.",
    "Это чувство можно выдержать. Ты учишься, а ученикам можно ошибаться 🚗"
]

@bot.message_handler(commands=["start", "help"])
def start(message):
    bot.reply_to(message, WELCOME)

@bot.message_handler(func=lambda message: True)
def answer(message):
    text = (message.text or "").lower()
    if any(w in text for w in ["нерв", "трев", "паник", "страш"]):
        reply = random.choice(SUPPORT["нерв"])
    elif any(w in text for w in ["экзам", "гаи", "сдач"]):
        reply = random.choice(SUPPORT["экзам"])
    elif any(w in text for w in ["руль", "вод", "машин", "дорог"]):
        reply = random.choice(SUPPORT["руль"])
    elif any(w in text for w in ["норм", "хорош", "спокой"]):
        reply = random.choice(SUPPORT["норм"])
    else:
        reply = random.choice(DEFAULT_REPLIES)
    bot.reply_to(message, reply)

@app.route("/", methods=["GET"])
def index():
    return "Bot is running ✅"

@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def webhook():
    update = telebot.types.Update.de_json(request.get_data().decode("utf-8"))
    bot.process_new_updates([update])
    return "OK", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    # For local testing only. Render uses gunicorn.
    app.run(host="0.0.0.0", port=port)
