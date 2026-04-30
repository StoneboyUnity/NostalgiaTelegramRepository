import sqlite3
from contextlib import contextmanager
from config import config


@contextmanager
def get_db():
    """Контекстный менеджер для работы с БД"""
    conn = sqlite3.connect(config.DATABASE)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"[DB Error] {e}")
        raise
    finally:
        conn.close()


def init_db():
    """Инициализация базы данных"""
    from database.models import create_tables
    create_tables()