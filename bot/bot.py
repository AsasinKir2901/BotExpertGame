
import telebot
from telebot import types
from config import API_TOKEN
from logic.characters import get_character

bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    characters = types.KeyboardButton("Персонажи")
    weapons = types.KeyboardButton("Оружие")
    artifacts = types.KeyboardButton("Артефакты")

    keyboard.add(characters, weapons)
    keyboard.add(artifacts)

    bot.send_message(
        message.chat.id,
        "Привет! Я Genshin Expert Bot.\n"
        "Выбери интересующий тебя раздел:",
        reply_markup=keyboard
    )



@bot.message_handler(
    func=lambda message: message.text == "Найти персонажа"
)
def ask_character(message):
    msg = bot.send_message(
        message.chat.id,
        "Введи имя персонажа:"
    )

    bot.register_next_step_handler(msg, search_character)



def search_character(message):
    character = get_character(message.text.strip())

    if character is None:
        bot.send_message(
            message.chat.id,
            "Персонаж не найден. Проверь написание имени."
        )
        return

    bot.send_message(
        message.chat.id,
        f"Имя: {character['name']}\n"
        f"Элемент: {character['elementText']}\n"
        f"Оружие: {character['weaponText']}\n"
        f"Редкость: {character['rarity']}★\n"
        f"Регион: {character['region']}"
    )



@bot.message_handler(func=lambda message: True)
def menu(message):

    if message.text == "Персонажи":
        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )

        keyboard.add("Найти персонажа")
        keyboard.add("Фильтрация персонажей")
        keyboard.add("Список всех персонажей")
        keyboard.add("Назад")

        bot.send_message(
            message.chat.id,
            "Выбери действие:",
            reply_markup=keyboard
        )

    elif message.text == "Оружие":
        bot.reply_to(
            message,
            "Раздел оружия пока разрабатывается."
        )

    elif message.text == "Артефакты":
        bot.reply_to(
            message,
            "Раздел артефактов пока разрабатывается."
        )

    elif message.text == "Назад":
        start(message)

    else:
        bot.reply_to(
            message,
            "Используй кнопки главного меню."
        )


print("Бот запущен!")
bot.infinity_polling()
