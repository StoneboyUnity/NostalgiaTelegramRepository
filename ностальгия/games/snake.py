import random

class SnakeGame:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.size = 20
        # Змейка начинается с 3 клеток
        self.snake = [(10, 10), (9, 10), (8, 10)]
        self.direction = 'right'
        self.next_direction = 'right'
        self.food = self.random_food()
        self.score = 0
        self.game_over = False
        self.won = False
    
    def random_food(self):
        while True:
            food = (random.randint(0, self.size - 1), random.randint(0, self.size - 1))
            if food not in self.snake:
                return food
    
    def move(self):
        if self.game_over:
            return
        
        self.direction = self.next_direction
        
        head = self.snake[0]
        if self.direction == 'right':
            new_head = (head[0] + 1, head[1])
        elif self.direction == 'left':
            new_head = (head[0] - 1, head[1])
        elif self.direction == 'up':
            new_head = (head[0], head[1] - 1)
        elif self.direction == 'down':
            new_head = (head[0], head[1] + 1)
        
        # Проверка столкновения со стенами
        if new_head[0] < 0 or new_head[0] >= self.size or new_head[1] < 0 or new_head[1] >= self.size:
            self.game_over = True
            return
        
        # ВАЖНО: Проверка столкновения с собой (исключая хвост, который удалится)
        # Если новая голова совпадает с любой частью змеи, кроме последней клетки
        if new_head in self.snake[:-1]:
            self.game_over = True
            return
        
        self.snake.insert(0, new_head)
        
        if new_head == self.food:
            self.score += 10
            self.food = self.random_food()
            if len(self.snake) == self.size * self.size:
                self.game_over = True
                self.won = True
        else:
            self.snake.pop()
    
    def change_direction(self, direction):
        opposite = {'right': 'left', 'left': 'right', 'up': 'down', 'down': 'up'}
        # Нельзя развернуться на 180 градусов
        if direction != opposite.get(self.direction):
            self.next_direction = direction
    
    def get_map_html(self):
        html = '<div class="game-board">'
        for i in range(self.size):
            html += '<div class="game-row">'
            for j in range(self.size):
                if (j, i) == self.food:
                    content = '🍎'
                elif (j, i) == self.snake[0]:
                    content = '🟡'  # Голова змейки
                elif (j, i) in self.snake[1:]:
                    content = '🟩'  # Тело
                else:
                    content = '⬛'
                html += f'<div class="game-cell">{content}</div>'
            html += '</div>'
        html += '</div>'
        return html