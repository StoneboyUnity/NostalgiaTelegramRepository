from games.pacman import PacmanGame
from games.snake import SnakeGame
from games.minesweeper import MinesweeperGame
from scores.score_manager import ScoreManager


class GameManager:
    """Менеджер для управления играми"""
    
    GAMES = {
        'pacman': PacmanGame,
        'snake': SnakeGame,
        'minesweeper': MinesweeperGame
    }
    
    def __init__(self):
        self._active_games = {}
    
    def get_or_create_game(self, game_type: str, user_id: str):
        game_id = f"{game_type}_{user_id}"
        
        if game_id not in self._active_games:
            if game_type not in self.GAMES:
                raise ValueError(f"Unknown game type: {game_type}")
            
            GameClass = self.GAMES[game_type]
            self._active_games[game_id] = GameClass()
            print(f"[GameManager] Created new game: {game_id}")
        
        return self._active_games[game_id]
    
    def remove_game(self, game_type: str, user_id: str):
        game_id = f"{game_type}_{user_id}"
        if game_id in self._active_games:
            del self._active_games[game_id]
            print(f"[GameManager] Removed game: {game_id}")
    
    def save_score_if_game_over(self, game_type: str, user_id: str, nickname: str, game):
        if game.game_over and hasattr(game, 'score') and user_id != 'guest':
            won = getattr(game, 'won', False)
            try:
                ScoreManager.save_score(int(user_id), nickname, game_type, game.score, won)
                print(f"[GameManager] Saved score: {user_id} - {game.score}")
            except Exception as e:
                print(f"[GameManager] Error saving score: {e}")
            self.remove_game(game_type, user_id)
            return True
        return False
    
    @staticmethod
    def get_game_state(game):
        try:
            return {
                'map_html': game.get_map_html(),
                'score': getattr(game, 'score', 0),
                'game_over': game.game_over,
                'won': getattr(game, 'won', False)
            }
        except Exception as e:
            print(f"[GameManager] Error getting game state: {e}")
            return {
                'map_html': '<div>Ошибка отображения игры</div>',
                'score': 0,
                'game_over': True,
                'won': False
            }
    
    def reset_game(self, game_type: str, user_id: str):
        self.remove_game(game_type, user_id)
        return self.get_or_create_game(game_type, user_id)