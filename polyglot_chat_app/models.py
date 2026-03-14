import uuid
import sqlite3
from datetime import datetime
from pymongo import MongoClient
from . import config

class DataBase:
    def __init__(self, db_path: str = config.DB_PATH, mongo_uri: str = config.MONGO_URI) -> None:
        self.db_path = db_path
        self.mongo_client = MongoClient(mongo_uri)
        self.mongo_db = self.mongo_client[config.MONGO_DB]

    def connect_sql(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def create_tables(self) -> None:
        with self.connect_sql() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    username TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            ''')
            conn.commit()

    def add_user(self, username: str) -> str:
        user_id = str(uuid.uuid4())
        self.create_tables()
        with self.connect_sql() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (id, username, created_at)
                VALUES (?, ?, ?)
            ''', (user_id, username, datetime.utcnow().isoformat()))
            conn.commit()
        return user_id

    def add_message(self, user_id: str, content: str) -> str:
        message_id = str(uuid.uuid4())
        message = {
            'id': message_id,
            'user_id': user_id,
            'content': content,
            'created_at': datetime.utcnow().isoformat()
        }
        self.mongo_db.messages.insert_one(message)
        return message_id

    def get_messages(self, user_id: str) -> list:
        messages = list(self.mongo_db.messages.find({'user_id': user_id}).sort('created_at', -1))
        return [(msg['content'], msg['created_at']) for msg in messages]