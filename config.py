from dotenv import load_dotenv
import os


"""
    Файл для настроек(токенб путь к БД)
"""
load_dotenv()

TELEGRAMM_BOT_TOKEN = os.getenv("TELEGRAMM_BOT_TOKEN")

DB_PATH = os.getenv("DB_PATH")