from database.db_manager import get_db


def create_tables():
    """Создание всех таблиц в БД"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                nickname TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                nickname TEXT NOT NULL,
                game_type TEXT NOT NULL,
                score INTEGER NOT NULL,
                won BOOLEAN DEFAULT 0,
                played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
            )
        ''')
        
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_scores_game ON scores(game_type)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_scores_score ON scores(score DESC)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_scores_user ON scores(user_id)')
        
        print("[DB] Tables created successfully")


def get_user_by_email(email):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id, nickname, password FROM users WHERE email = ?', (email,))
        return cursor.fetchone()


def get_user_by_id(user_id):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id, email, nickname, created_at FROM users WHERE id = ?', (user_id,))
        return cursor.fetchone()


def get_user_by_nickname(nickname):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM users WHERE nickname = ?', (nickname,))
        return cursor.fetchone()


def create_user(email, hashed_password, nickname):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (email, password, nickname)
            VALUES (?, ?, ?)
        ''', (email, hashed_password, nickname))
        return cursor.lastrowid


def update_user_nickname(user_id, new_nickname):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET nickname = ? WHERE id = ?', (new_nickname, user_id))
        return cursor.rowcount > 0


def update_user_password(user_id, new_hashed_password):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET password = ? WHERE id = ?', (new_hashed_password, user_id))
        return cursor.rowcount > 0


def email_exists(email):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM users WHERE email = ?', (email,))
        return cursor.fetchone() is not None


def nickname_exists(nickname, exclude_user_id=None):
    with get_db() as conn:
        cursor = conn.cursor()
        if exclude_user_id:
            cursor.execute('SELECT id FROM users WHERE nickname = ? AND id != ?', (nickname, exclude_user_id))
        else:
            cursor.execute('SELECT id FROM users WHERE nickname = ?', (nickname,))
        return cursor.fetchone() is not None