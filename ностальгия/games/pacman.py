class PacmanGame:
    def __init__(self):
        self.reset()
    
    def reset(self):
        # Упрощённая карта для тестирования
        self.rows = 15
        self.cols = 15
        self.map = [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,0,1,1,1,1,1,0,1,0,1],
            [1,0,1,1,1,0,1,1,1,1,1,0,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,0,1,0,1,1,1,0,1,0,1],
            [1,0,0,0,0,0,1,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,0,1,1,1,0,1,1,1,1,1],
            [0,0,0,0,1,0,0,0,0,0,1,0,0,0,0],
            [1,1,1,1,1,0,1,1,1,0,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,0,1,1,1,1,1,0,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
        ]
        
        # Находим стартовую позицию (первая пустая клетка)
        self.pacman_x = 1
        self.pacman_y = 1
        self.direction = 'right'
        self.next_direction = 'right'
        self.score = 0
        self.dots_left = sum(row.count(0) for row in self.map)
        self.game_over = False
        self.won = False
    
    def can_move(self, x, y, direction):
        new_x, new_y = x, y
        if direction == 'right': new_x += 1
        elif direction == 'left': new_x -= 1
        elif direction == 'up': new_y -= 1
        elif direction == 'down': new_y += 1
        
        # Проверка границ
        if new_x < 0 or new_x >= self.cols or new_y < 0 or new_y >= self.rows:
            return False
        
        return self.map[new_y][new_x] != 1
    
    def move(self, direction):
        if self.game_over:
            return
        
        # Запоминаем желаемое направление, если оно возможно
        if direction in ['right', 'left', 'up', 'down']:
            if self.can_move(self.pacman_x, self.pacman_y, direction):
                self.next_direction = direction
        
        # Пытаемся двигаться в выбранном направлении
        if self.can_move(self.pacman_x, self.pacman_y, self.next_direction):
            self.direction = self.next_direction
        
        # Вычисляем новые координаты
        new_x, new_y = self.pacman_x, self.pacman_y
        if self.direction == 'right': new_x += 1
        elif self.direction == 'left': new_x -= 1
        elif self.direction == 'up': new_y -= 1
        elif self.direction == 'down': new_y += 1
        
        # Проверка границ
        if new_x < 0 or new_x >= self.cols or new_y < 0 or new_y >= self.rows:
            return
        
        self.pacman_x = new_x
        self.pacman_y = new_y
        
        # Сбор точек
        if self.map[self.pacman_y][self.pacman_x] == 0:
            self.map[self.pacman_y][self.pacman_x] = 2  # 2 = точка собрана
            self.score += 10
            self.dots_left -= 1
        
        # Проверка победы
        if self.dots_left == 0:
            self.game_over = True
            self.won = True
    
    def get_map_html(self):
        html = '<div class="game-board">'
        for i in range(self.rows):
            html += '<div class="game-row">'
            for j in range(self.cols):
                if self.pacman_x == j and self.pacman_y == i and not self.game_over:
                    # Стрелка направления Pacman
                    arrows = {'right': '▶', 'left': '◀', 'up': '▲', 'down': '▼'}
                    content = arrows.get(self.direction, '●')
                elif self.map[i][j] == 1:
                    content = '█'
                elif self.map[i][j] == 0:
                    content = '·'
                else:
                    content = ' '
                html += f'<div class="game-cell">{content}</div>'
            html += '</div>'
        html += '</div>'
        return html