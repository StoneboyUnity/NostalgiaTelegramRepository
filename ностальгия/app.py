from flask import Flask, render_template
from config import config
from database.db_manager import init_db
from scores.score_manager import ScoreManager

# Создаём приложение
app = Flask(__name__)
app.config['SECRET_KEY'] = config.SECRET_KEY
app.config['DEBUG'] = config.DEBUG

# Инициализация БД
init_db()

# Регистрация Blueprints
from auth.auth_routes import auth_bp
from games.game_routes import game_bp
from scores.score_routes import scores_bp

app.register_blueprint(auth_bp)
app.register_blueprint(game_bp)
app.register_blueprint(scores_bp)


@app.route('/')
def index():
    """Главная страница"""
    try:
        pacman_scores = ScoreManager.get_top_scores('pacman', 5)
        snake_scores = ScoreManager.get_top_scores('snake', 5)
        minesweeper_scores = ScoreManager.get_top_scores('minesweeper', 5)
    except Exception as e:
        print(f"Error loading scores: {e}")
        pacman_scores = []
        snake_scores = []
        minesweeper_scores = []
    
    return render_template('index.html', 
                         pacman_scores=pacman_scores,
                         snake_scores=snake_scores,
                         minesweeper_scores=minesweeper_scores)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)