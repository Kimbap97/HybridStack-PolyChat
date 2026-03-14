import os

DB_PATH = 'chat.db'
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
MONGO_DB = 'chat_app'