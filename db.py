"""
    Файл для работы с БД
"""
import config
def get_db_connection(): #функция подключения к БД
    conn = sqlite3.connect(config.DB_PATH) # подключаемся к БД через путь в config.py
    return conn #возвращаем объект соединения