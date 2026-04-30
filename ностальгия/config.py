import os
import secrets

class Config:
    """Конфигурация приложения"""
    
    # Секретный ключ
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY', secrets.token_hex(32))
    
    # База данных
    DATABASE = 'users.db'
    
    # Настройки игр
    SNAKE_SPEED = 150  # миллисекунд
    PACMAN_SPEED = 200
    
    # Лимиты
    MAX_SCORES_PER_PAGE = 10
    MIN_PASSWORD_LENGTH = 6
    MIN_NICKNAME_LENGTH = 3
    
    # Пути
    TEMPLATES_FOLDER = 'templates'
    STATIC_FOLDER = 'static'
    
    # Режим отладки
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

config = Config()