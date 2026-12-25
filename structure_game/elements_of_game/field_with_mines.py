# Python 3.14.0

""" Файл содержит в себе класс, который создает поле,
 на котором будут размещаться сапёрные ячейки. """

import tkinter as tk  # Встроенный модуль.

# Мои модули.
from structure_game.elements_of_game.buttons import Cells
from structure_game.elements_of_game.configs import list_with_cells, size, color_cells
from structure_game.elements_of_game.matrix import create_minefield
from structure_game.elements_of_game.actions import Actions

class Field():

    """
    Класс создает поле, на котором будут размещаться все сапёрные ячейки.

    Аргументы:
    - window - окно, где будет размещаться поле;
    - color - начальный цвет поля;
    - timer - кнопка таймера.
    """
    
    def __init__(self, window: tk.Tk, color: str, timer):

        self.field = tk.Canvas(master=window, bg=color, highlightthickness = 0)  # Само поле.
        minefield = create_minefield(9)  # Матрица с бомбами и цифрами.
        
        for i in range(size):
            row = []  # По х все ячейки. ючаьцищдйифуьмикцчцнйдф
            for j in range(size):
                # Здесь уже по у. фюрубядюёйтчфдшбдетачедсвгчщаыя
                btn = Cells(master=self.field, 
                            color=color_cells if color_cells != "random" else Actions.random_color(), 
                            row=i, 
                            column=j, 
                            color_field=color, 
                            matrix_with_meanings=minefield,
                            timer=timer)
                btn.grid()  # На поле размещаем. Мяв, хрень какая-то...цеьиёючгьхёщтшзчееёд
                row.append(btn)  # Параллельно оставляем ссылку на виджет (удалять потом же).

            list_with_cells.append(row)  # Добавляем строки, создавая таким образом матрицу из виджетов.


    def place(self):
        # Просто размещаем.
        self.field.place(x=25, y=100)

    def winfo_children(self):
        return self.field.winfo_children()
    
    def __call__(self):
        return self.field
