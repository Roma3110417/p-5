import telebot
import time
import random

    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("7730276851:AAGLo9_flKa1NMGcEw6_KC4gcFFQkU6Dptk")
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
        bot.reply_to(message, "Привет! Я твой Telegram бот, который рассказывает пользователям интересные факты про экологию!")


messages = [
    "Ежегодно в воды Мирового океана сбрасывается свыше 6 млрд кг отходов, основную часть которых составляет пластик.",
    "В Тихом океане есть мусорное пятно, площадь которого достигает 1,5 млн км², что больше площади большинства стран мира",
    "Ежегодно на Земле высаживается лишь около 10% деревьев от того их числа, которое вырубается за тот же срок"
]


offset = 0

def get_updates():
    global offset
    updates = bot.get_updates(offset=offset, timeout=10)
    for update in updates:
        offset = update.update_id + 1
    return updates

while True:
    updates = get_updates()
    for update in updates:
        if update.message:
            chat_id = update.message.chat.id
            text = update.message.text

            if text == '/start':
                bot.send_message(chat_id=chat_id, text="Привет! Напиши /random для получения случайной надписи.")
            elif text == '/random':
                message = random.choice(messages)
                bot.send_message(chat_id=chat_id, text=message)
    time.sleep(1)




