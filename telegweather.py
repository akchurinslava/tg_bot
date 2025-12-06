from pyowm import OWM
from pyowm.utils import config
from pyowm.utils import timestamps
import telebot

owm = OWM('d5666ecdd24c4302ddf8185dde9103cb')
mgr = owm.weather_manager()
bot = telebot.TeleBot("5088860266:AAGdkaA8QPvE4KdF-EPsD3XTbKrapheSPKA")

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
	bot.reply_to(message, "Hey! please introduce a city, for example: London")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
        observation = mgr.weather_at_place( message.text)
        w = observation.weather
        tempa=w.temperature('celsius')['temp']
        answer='In town ' + message.text + ' now ' + w.detailed_status +'\n'
        answer+= ('Temperature now about ' + str(tempa)) + '\n\n'
        if tempa<10:
            answer+=('Very cold, stay at home')
        elif tempa>10:
            answer+=('Still stay at home')
        elif tempa>20:
            answer+=('Very hot, stay at home again')   
        bot.send_message(message.chat.id, answer)

	
bot.polling(none_stop=True)
