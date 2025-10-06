import sqlite3
import conf

class DataBase:
	def __init__(self, name=conf.DB):
		self.conn = sqlite3.connect(name)
		self.cursor = self.conn.cursor()

	def add(self, photo: str, keywords: list):
		self.cursor.execute(
			'INSERT INTO `wallpapers` \
				(`photo`, `keywords`) \
				VALUES(?, ?)',
			(photo, ' '.join(keywords))
		)

		self.commit()

	def fetch(self, keyword):
		return self.cursor.execute(
			'SELECT photo FROM `wallpapers` WHERE keywords LIKE \'%\'||?||\'%\'',
			(keyword,)
		).fetchall()

	def commit(self):
		self.conn.commit()

	def close(self):
		self.conn.close()

	def __enter__(self):
		return self

	def __exit__(self, type, value, traceback):
		self.close()