import telebot
from db import DataBase

from PIL import Image
import io

import conf

bot = telebot.TeleBot(conf.TOKEN)


@bot.message_handler(commands=['start'])
def desc(message):
	bot.send_message(
		message.chat.id, 
			'<b> Hello, My Name Is Wall-Papercisco (if you remembered San Francisco, youre right). </b>' + '\n' + 
			'<em> Use \'/search *query\' to find a wallpaper </em>',
		parse_mode='html'
	)


@bot.message_handler(commands=['search'])
def search(message) -> list:
	keywords = message.text.split()[1:]
	res = [] # results

	for kw in keywords: # kw = keyword
		with DataBase() as wp: # wp = wallpapers
			overlaps = wp.fetch(kw)

			for overlap in overlaps:
				if not overlap[0] in res:
					res.append(overlap[0])

	for r in res: # r = result of query
		bot.send_photo(
			message.chat.id, 
			Image.open(io.BytesIO(r))
		)

	if not res:
		bot.send_message(
			message.chat.id,
			'<b> Sorry, I Haven\'t found anything. Try Another Query, PLZ </b>',
			parse_mode='html'
		)


bot.polling(none_stop=True)