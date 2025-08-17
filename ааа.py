
import pygame
import json
import os

# 1. Ініціалізація Pygame
pygame.init()

# 2. Налаштування вікна
window_size = (600, 400)
window = pygame.display.set_mode(window_size)
pygame.display.set_caption("Меню зі складністю")

# 3. Ініціалізація шрифту
pygame.font.init()
main_font = pygame.font.Font(None, 36)

# 4. Файл для збереження складності
filename = "settings.json"

# 5. Варіанти складності
difficulties = ["легкий", "середній", "важкий"]
current_index = 0

# 6. Завантажуємо складність з файлу, якщо існує
if os.path.exists(filename):
    with open(filename, "r") as f:
        data = json.load(f)
        if data.get("difficulty") in difficulties:
            current_index = difficulties.index(data["difficulty"])
else:
    # Якщо файлу немає - створюємо з легким рівнем складності за замовчуванням
    with open(filename, "w") as f:
        json.dump({"difficulty": difficulties[0]}, f)

# 7. Клас кнопки
class Button:
    def __init__(self, x, y, width, height, color, text, text_color=(0, 0, 0)):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text = text
        self.text_color = text_color
        self.font = pygame.font.Font(None, 28)

    def draw(self):
        pygame.draw.rect(window, self.color, self.rect)
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        window.blit(text_surf, text_rect)

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)

# 8. Створення кнопок
play_button = Button(200, 80, 200, 50, (200, 200, 200), "Грати")
settings_button = Button(200, 160, 200, 50, (20, 200, 200), "Складність")
exit_button = Button(200, 240, 200, 50, (200, 200, 200), "Вийти")

# 9. Основний цикл гри
running = True
while running:
    window.fill((225, 225, 225))

    # Відображаємо текст із поточною складністю
    diff_text = main_font.render("Складність: " + difficulties[current_index], True, (0, 0, 0))
    window.blit(diff_text, (180, 20))

    # Малюємо кнопки
    play_button.draw()
    settings_button.draw()
    exit_button.draw()

    pygame.display.update()

    # Обробка подій
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if play_button.is_clicked(event):
            print("Гра запускається із складністю:", difficulties[current_index])

        if settings_button.is_clicked(event):
            current_index = (current_index + 1) % len(difficulties)
            with open(filename, "w") as f:
                json.dump({"difficulty": difficulties[current_index]}, f)

        if exit_button.is_clicked(event):
            print("Вихід...")
            running = False

pygame.quit()
