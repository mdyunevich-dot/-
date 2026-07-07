import random

class MinefieldProcessor:
    """Класс бизнес-логики игры 'Опасные Квадраты' (Минное поле)."""
    def __init__(self):
        self.grid_size = 4  # Сетка 4х4
        self.total_cells = self.grid_size * self.grid_size
        self.cell_width = 100
        self.cell_height = 100
        
        # Координаты игрока-курсора
        self.player_x = 0
        self.player_y = 0
        
        # Список проверенных безопасных клеток
        self.visited_cells = set()
        
        # Задача №3: Случайный выбор 3 уникальных мин при старте
        all_cells = list(range(self.total_cells))
        self.mines = set(random.sample(all_cells, 3))
        
        # Статус игры и текст предупреждений
        self.game_status = 'playing'
        self.warning_text = "Игра началась! Исследуйте поле."

    def move_player(self, dx, dy):
        """Задача №2: Перемещение точки-курсора стрелками."""
        if self.game_status != 'playing':
            return
            
        new_x = self.player_x + dx
        new_y = self.player_y + dy
        
        if 0 <= new_x < self.grid_size and 0 <= new_y < self.grid_size:
            self.player_x = new_x
            self.player_y = new_y
            self.warning_text = f"Курсор перемещен в сектор ({self.player_x + 1}, {self.player_y + 1})."

    def check_current_sector(self):
        """Задача №4: Проверка текущего сектора при нажатии кнопки."""
        if self.game_status != 'playing':
            return

        current_index = self.player_y * self.grid_size + self.player_x
        
        if current_index in self.mines:
            self.game_status = 'game_over'
            self.warning_text = "БАБАХ! Вы наступили на мину! Игра окончена."
        else:
            self.visited_cells.add(current_index)
            self.warning_text = f"Сектор ({self.player_x + 1}, {self.player_y + 1}) безопасен!"
            
            # Проверка условия победы (16 - 3 = 13 безопасных клеток)
            if len(self.visited_cells) == (self.total_cells - len(self.mines)):
                self.game_status = 'victory'
                self.warning_text = "ПОБЕДА! Все безопасные секторы успешно пройдены!"
