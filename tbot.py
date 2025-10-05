import telebot
import random
import requests
from datetime import datetime

token = "8487068602:AAGOQSJ0bavVemGuBcmzpIvSVOt2atmQzyI"

stories = [
    'Почему программисты путают Хэллоуин и Рождество?\nПотому что Oct 31 == Dec 25!',
    'Программист звонит в библиотеку:\n— У вас есть книги по уходу за большими пандами?\n— Да, конечно.\n— Отлично! Тогда зарезервируйте для меня одну на субботу вечером.',
    'Как объяснять разным специалистам, что сервер лежит?\n— Бухгалтеру: представьте, что вашу расчетную ведомость съел хомяк.',
    'Приходит программист к врачу. Врач говорит:\n— На что жалуетесь?\n— Доктор, у меня вот здесь printf ничего не выводит...'
]


bot = telebot.TeleBot(token)


@bot.message_handler(commands=['start'])
def hello_message(message):
    bot.send_message(message.chat.id, "Привет! ")


@bot.message_handler(commands=['commands'])
def show_commands(message):
    commands_text = """
Доступные команды:
/anecdote - Случайный анекдот
/name - Узнать имя бота  
/help - Помощь

Или просто напиши:
"анекдот" - для анекдота
"имя" - для имени бота
    """
    bot.send_message(message.chat.id, commands_text)


@bot.message_handler(commands=['anecdote'])
def anecdote_command(message):
    story = random.choice(stories)
    bot.send_message(message.chat.id, story)


@bot.message_handler(commands=['name'])
def name_command(message):
    bot.send_message(message.chat.id, "Меня зовут Simple Bot! 🤖")


@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = "Просто используй команды из /commands или пиши словами: анекдот, имя"
    bot.send_message(message.chat.id, help_text)


@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = message.text.lower()

    if text == "анекдот":
        story = random.choice(stories)
        bot.send_message(message.chat.id, story)
    elif text == "имя":
        bot.send_message(message.chat.id, "Меня зовут Simple Bot! 🤖")
    else:
        bot.send_message(message.chat.id, "Неизвестная команда \nНапиши /commands для списка команд")

print("Бот запущен...")
bot.polling()

