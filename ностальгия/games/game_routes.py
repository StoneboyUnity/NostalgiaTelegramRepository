from flask import Blueprint, render_template, request, jsonify, session, redirect
from games.game_manager import GameManager

game_bp = Blueprint('games', __name__)
game_manager = GameManager()


@game_bp.route('/game/<game_name>')
def game_page(game_name):
    """Страница игры"""
    if game_name not in GameManager.GAMES:
        return redirect('/')
    return render_template('game.html', game_name=game_name.upper(), game_type=game_name)


@game_bp.route('/api/game/<game_type>', methods=['POST'])
def game_api(game_type):
    """API для игр"""
    if game_type not in GameManager.GAMES:
        return jsonify({'error': 'Unknown game'}), 400
    
    data = request.json
    action = data.get('action')
    user_id = str(session.get('user_id', 'guest'))
    nickname = session.get('nickname', 'Guest')
    
    try:
        if action == 'get_state':
            game = game_manager.get_or_create_game(game_type, user_id)
            return jsonify(game_manager.get_game_state(game))
        
        elif action == 'reset':
            game = game_manager.reset_game(game_type, user_id)
            return jsonify(game_manager.get_game_state(game))
        
        elif action == 'move':
            game = game_manager.get_or_create_game(game_type, user_id)
            
            if game_type == 'pacman':
                direction = data.get('direction')
                if direction:
                    game.move(direction)
            elif game_type == 'snake':
                game.move()
            else:
                return jsonify({'error': 'Move not supported'}), 400
            
            if game.game_over and user_id != 'guest' and hasattr(game, 'score'):
                won = getattr(game, 'won', False)
                from scores.score_manager import ScoreManager
                ScoreManager.save_score(int(user_id), nickname, game_type, game.score, won)
                game_manager.remove_game(game_type, user_id)
            
            return jsonify(game_manager.get_game_state(game))
        
        elif action == 'direction' and game_type == 'snake':
            game = game_manager.get_or_create_game(game_type, user_id)
            direction = data.get('direction')
            if direction:
                game.change_direction(direction)
            return jsonify({'status': 'ok'})
        
        elif action == 'reveal' and game_type == 'minesweeper':
            game = game_manager.get_or_create_game(game_type, user_id)
            x = data.get('x')
            y = data.get('y')
            if x is not None and y is not None:
                game.reveal(x, y)
            
            if game.game_over and user_id != 'guest' and hasattr(game, 'score'):
                won = getattr(game, 'won', False)
                from scores.score_manager import ScoreManager
                ScoreManager.save_score(int(user_id), nickname, game_type, game.score, won)
                game_manager.remove_game(game_type, user_id)
            
            return jsonify(game_manager.get_game_state(game))
        
        elif action == 'toggle_flag' and game_type == 'minesweeper':
            game = game_manager.get_or_create_game(game_type, user_id)
            x = data.get('x')
            y = data.get('y')
            if x is not None and y is not None:
                game.toggle_flag(x, y)
            return jsonify(game_manager.get_game_state(game))
        
        elif action == 'auto_reveal' and game_type == 'minesweeper':
            game = game_manager.get_or_create_game(game_type, user_id)
            x = data.get('x')
            y = data.get('y')
            if x is not None and y is not None:
                game.auto_reveal_around(x, y)
            return jsonify(game_manager.get_game_state(game))
        
        else:
            return jsonify({'error': 'Unknown action'}), 400
            
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"[Game API Error] {e}")
        return jsonify({'error': str(e), 'map_html': '<div>Ошибка игры</div>', 'score': 0, 'game_over': True, 'won': False}), 500