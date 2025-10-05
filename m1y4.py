import telebot
API_TOKEN = "<api_token>"
    # Инициализация бота с использованием его токена
bot = telebot.TeleBot("8320495919:AAHxcOZhqebJqcSt3AiaF6u9s-kVnBkhupw")

@bot.message_handler(commands=['dice'])
def send_dice(message):
    count = bot.send_dice(message.chat.id, "🎳")
    bot.reply_to(message, f"тебе выпало {count.dice.value}")


@bot.message_handler(commands=["poll"])
def create_poll(message):
    bot.send_message(message.chat.id, "просто мини тест по любым темам")
    answer_options = ["нет", "да"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="ты создал вселенную?",
        options=answer_options,
        type="quiz",
        correct_option_id=1,
        is_anonymous=False,
    )
    answer_options = ["0", "1", "2", "3","4", "5",]

    bot.send_poll(
        chat_id=message.chat.id,
        question="На сколько тебе понравился урок?",
        options=answer_options,
        type="quiz",
        correct_option_id=5,
        is_anonymous=False,
    )
    answer_options = ["нет", "да"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="ты красивая(ый)?",
        options=answer_options,
        type="quiz",
        correct_option_id=1,
        is_anonymous=False,
    )
    # Обработчик команды '/start' и '/hello'
@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
        bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!')
    
    # Обработчик команды '/heh'
@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)
    
# Запуск бота
bot.polling()
