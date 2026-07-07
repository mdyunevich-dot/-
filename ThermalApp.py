import sys
import pygame
from VisionProcessor import MinefieldProcessor

class ThermalApp:
    """Класс графического интерфейса приложения на Pygame."""
    def __init__(self):
        pygame.init()
        pygame.font.init()
        
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Вариант 25: Опасные Квадраты")
        
        # Цветовая палитра
        self.COLOR_BG = (240, 240, 240)
        self.COLOR_GRID = (50, 50, 50)
        self.COLOR_VISITED = (200, 230, 201)
        self.COLOR_CURSOR = (33, 150, 243)
        self.COLOR_BTN = (76, 175, 80)
        self.COLOR_BTN_HOVER = (67, 160, 71)
        self.COLOR_TEXT = (33, 33, 33)
        self.COLOR_TAB = (180, 180, 180)
        self.COLOR_TAB_ACTIVE = (255, 255, 255)
        
        # Гарантированные встроенные шрифты Pygame
        self.font = pygame.font.Font(None, 24)
        self.font_bold = pygame.font.Font(None, 26)
        
        self.game = MinefieldProcessor()
        self.clock = pygame.time.Clock()
        
        # Задача №1: Прямоугольники вкладок
        self.active_tab = 0
        self.tab1_rect = pygame.Rect(10, 10, 190, 40)
        self.tab2_rect = pygame.Rect(205, 10, 190, 40)
        
        # Задача №1: Кнопка «Проверить сектор»
        self.btn_rect = pygame.Rect(480, 450, 280, 50)
        self.flash_timer = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = event.pos
                if self.tab1_rect.collidepoint(mouse_pos):
                    self.active_tab = 0
                elif self.tab2_rect.collidepoint(mouse_pos):
                    self.active_tab = 1
                elif self.active_tab == 0 and self.btn_rect.collidepoint(mouse_pos):
                    self.game.check_current_sector()
                    if self.game.game_status == 'game_over':
                        self.flash_timer = 15
                        
            elif event.type == pygame.KEYDOWN and self.active_tab == 0:
                if event.key == pygame.K_LEFT:
                    self.game.move_player(-1, 0)
                elif event.key == pygame.K_RIGHT:
                    self.game.move_player(1, 0)
                elif event.key == pygame.K_UP:
                    self.game.move_player(0, -1)
                elif event.key == pygame.K_DOWN:
                    self.game.move_player(0, 1)
                elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    self.game.check_current_sector()
                    if self.game.game_status == 'game_over':
                        self.flash_timer = 15

    def draw_tabs(self):
        t1_color = self.COLOR_TAB_ACTIVE if self.active_tab == 0 else self.COLOR_TAB
        pygame.draw.rect(self.screen, t1_color, self.tab1_rect, border_top_left_radius=5, border_top_right_radius=5)
        pygame.draw.rect(self.screen, self.COLOR_GRID, self.tab1_rect, 1, border_top_left_radius=5, border_top_right_radius=5)
        t1_text = self.font_bold.render("Control / Grid", True, self.COLOR_TEXT)
        self.screen.blit(t1_text, (self.tab1_rect.x + 15, self.tab1_rect.y + 10))

        t2_color = self.COLOR_TAB_ACTIVE if self.active_tab == 1 else self.COLOR_TAB
        pygame.draw.rect(self.screen, t2_color, self.tab2_rect, border_top_left_radius=5, border_top_right_radius=5)
        pygame.draw.rect(self.screen, self.COLOR_GRID, self.tab2_rect, 1, border_top_left_radius=5, border_top_right_radius=5)
        t2_text = self.font_bold.render("Rules / Guide", True, self.COLOR_TEXT)
        self.screen.blit(t2_text, (self.tab2_rect.x + 20, self.tab2_rect.y + 10))

    def draw_game_tab(self):
        start_x, start_y = 40, 120
        # Задача №2: Сетка 4х4
        for row in range(self.game.grid_size):
            for col in range(self.game.grid_size):
                cell_rect = pygame.Rect(start_x + col * self.game.cell_width, start_y + row * self.game.cell_height, self.game.cell_width, self.game.cell_height)
                cell_idx = row * self.game.grid_size + col
                pygame.draw.rect(self.screen, self.COLOR_VISITED if cell_idx in self.game.visited_cells else (255, 255, 255), cell_rect)
                pygame.draw.rect(self.screen, self.COLOR_GRID, cell_rect, 2)
        
        # Задача №2: Отображение курсора
        cx = start_x + self.game.player_x * self.game.cell_width + self.game.cell_width // 2
        cy = start_y + self.game.player_y * self.game.cell_height + self.game.cell_height // 2
        pygame.draw.circle(self.screen, self.COLOR_CURSOR, (cx, cy), 15)
        pygame.draw.circle(self.screen, (255, 255, 255), (cx, cy), 5)

        # Задача №1: Инфо-панель для вывода текста
        info_rect = pygame.Rect(480, 120, 280, 300)
        pygame.draw.rect(self.screen, (255, 255, 255), info_rect, border_radius=5)
        pygame.draw.rect(self.screen, self.COLOR_GRID, info_rect, 2, border_radius=5)
        
        title_text = self.font_bold.render("Sector Monitor:", True, (100, 100, 100))
        self.screen.blit(title_text, (495, 135))
        
        words = self.game.warning_text.split(' ')
        lines, current_line = [], ""
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if self.font.size(test_line) < 250:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        if current_line: lines.append(current_line)
            
        for i, line in enumerate(lines):
            self.screen.blit(self.font.render(line, True, self.COLOR_TEXT), (495, 175 + i * 25))

        # Задача №1: Кнопка «Проверить сектор»
        mouse_pos = pygame.mouse.get_pos()
        btn_color = self.COLOR_BTN_HOVER if self.btn_rect.collidepoint(mouse_pos) else self.COLOR_BTN
        if self.game.game_status != 'playing': btn_color = (160, 160, 160)
            
        pygame.draw.rect(self.screen, btn_color, self.btn_rect, border_radius=5)
        pygame.draw.rect(self.screen, self.COLOR_GRID, self.btn_rect, 1, border_radius=5)
        self.screen.blit(self.font_bold.render("Check Sector", True, (255, 255, 255)), (self.btn_rect.x + 75, self.btn_rect.y + 13))

    def draw_info_tab(self):
        content_rect = pygame.Rect(40, 120, 720, 430)
        pygame.draw.rect(self.screen, (255, 255, 255), content_rect, border_radius=5)
        pygame.draw.rect(self.screen, self.COLOR_GRID, content_rect, 1, border_radius=5)
        
        rules = [
            "Вариант 25: Проект игры 'Минное поле'", "", "Правила игры:",
            "1. Игровое поле состоит из скрытых квадратов сетки 4x4.",
            "2. Управляйте синим курсором с помощью СТРЕЛОК на клавиатуре.",
            "3. При старте на поле случайно генерируются 3 скрытые мины.",
            "4. Встаньте на ячейку и нажмите кнопку 'Check Sector' для исследования.",
            "5. Наступление на мину вызывает красную вспышку и завершает игру.",
            "6. Цель: Успешно исследовать все 13 безопасных квадратов на поле."
        ]
        for i, rule in enumerate(rules):
            text_surf = self.font_bold.render(rule, True, self.COLOR_TEXT) if i in (0, 2) else self.font.render(rule, True, self.COLOR_TEXT)
            self.screen.blit(text_surf, (60, 150 + i * 30))

    def run(self):
        while True:
            self.handle_events()
            self.screen.fill(self.COLOR_BG)
            self.draw_tabs()
            
            if self.active_tab == 0: self.draw_game_tab()
            elif self.active_tab == 1: self.draw_info_tab()
                
            if self.flash_timer > 0:
                if self.flash_timer % 2 == 0: self.screen.fill((244, 67, 54))
                self.flash_timer -= 1
                
            pygame.display.flip()
            self.clock.tick(30)

if __name__ == "__main__":
    app = ThermalApp()
    app.run()
