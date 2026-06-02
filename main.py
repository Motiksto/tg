import telebot
import time

TOKEN = '8887804592:AAHMnvEOgMi65zLoSMr_20FK7NOXAFx-5EQ'
bot = telebot.TeleBot(TOKEN)
# мой бот ссылка в тг -- @alexeyalexey123123123bot

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_chat_action(message.chat.id, 'typing')
    time.sleep(1.5)
    bot.reply_to(message, "Привет! Я бот, который может помочь тебе с различными задачами. Чем я могу помочь тебе сегодня?Work from Матвейs PC")

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.send_chat_action(message.chat.id, 'typing')
    time.sleep(1)
    bot.reply_to(message, "Я могу помочь тебе, доступные команды:\n/start - начать общение\n/help - получить помощь")

bot.infinity_polling()
