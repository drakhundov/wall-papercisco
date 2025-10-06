from db import DataBase

photo_path = 'image.png'
keywords = []


photo = open(photo_path, 'rb').read()

with DataBase() as wp:
	wp.add(photo, keywords)
	