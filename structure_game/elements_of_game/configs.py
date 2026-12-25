# Python 3.14.0

"""Файл со всеми важными глобальными данными."""

# Импортирум.
import structure_game.elements_of_game.db_work.read_file as module
import tkinter as tk
from webbrowser import open_new

window = tk.Tk()  # Основное окно приложения.

# Пользователь должен почитать политику конфиденциальности при первом открытии.
# Не зря же я её писал =) 
if int(module.search_ProgressInGame("counter_all_games")) == 0:
    open_new("structure_game\\images\\privacy_policy.html")

# Словарь со всеми флажками.
images_flags = {
    "aqua": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//aqua_flags.png"), 
    "blue": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//blue_flags.png"),
    "green": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//green_flags.png"),
    "orange": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//orange_flags.png"),
    "pink": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//pink_flags.png"),
    "violet": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//violet_flags.png"),
    "yellow": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//yellow_flags.png"),
    "red": tk.PhotoImage(file="structure_game//images//for_use_in_game//flags//red_flags.png")
}

# Словарь с изображениями цветов в виде кружков.
interface_colors = {
    'red': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//red_color.png'), 
    'orange': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//orange_color.png'), 
    'yellow': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//yellow_color.png'), 
    'lightgreen': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//lightgreen_color.png'), 
    'green': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//green_color.png'), 
    'aqua': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//aqua_color.png'),  
    'blue': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//blue_color.png'), 
    'violet': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//violet_color.png'), 
    'darkviolet': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//darkviolet_color.png'), 
    'pink': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//pink_color.png'),
    'lightgrey': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//lightgrey_color.png'),
    'grey': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//grey_color.png'),
    'white': tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//white_color.png'),
    "random": tk.PhotoImage(file='structure_game//images//for_use_in_game//interface_colors//random_color.png')
}

is_game=False  # Переменная отвечает за выполняемость игровых циклов.
list_with_cells=[]  # Список, куда будут занесены все ссылки на ячейки.

size = 9  # Начальный размер поля.

# Количество ячеек, флагов, бомб.
counter_cells = size**2
counter_flags = tk.IntVar(value={9: 10, 15: 35, 21: 99}[size])
counter_bombs = {9: 10, 15: 35, 21: 99}[size]

# Данные, которые могли быть изменены при предыдущем запуске. Берутся из базы данных.
color_cells = module.search_ProgressInGame("color_buttons")  # Цвет ячейки
color_field = module.search_ProgressInGame("color_minefield")  # Цвет поля
color_window = module.search_ProgressInGame("color_window")  # Цвет окна
color_flag = module.search_ProgressInGame("color_flag")  # Цвет флажков
step_for_prize = module.search_ProgressInGame("win_to_prize")  # Шаг до приза

# Баланс пользователя.
counter_money = tk.IntVar(value=int(module.search_ProgressInGame("money")))
