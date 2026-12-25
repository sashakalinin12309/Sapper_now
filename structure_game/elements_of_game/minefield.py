# Python 3.14.0

""" Данный файл содержит класс окна приложения,
 где будет происходит игра. """

# Импортируем встроенные модули для графического интерфейса.
import tkinter as tk
from tkinter import messagebox

# Импортируем свои модули.
from structure_game.elements_of_game.field_with_mines import Field
from structure_game.elements_of_game.buttons import RestartButton, CounterFlags, Timer
from structure_game.elements_of_game.menu import SappersMenu
from structure_game.elements_of_game.configs import color_field, color_window, window, counter_money

class MineField():

    """
    Класс создает главное окно приложения 'Сапёр', где будет происходит процесс игры,
    размещение меню, виджета с количеством монет и подобное.
    """

    def __init__(self):

        self.root: tk.Tk = window  # Инициализируем уже созданное окно Tk()
        self.root.geometry('300x400')  # Определяем его размер.
        self.root.title("Сапёр")  # Даем ему название.
        try:  # Устанавливаем ему иконку.
            self.root.iconbitmap("structure_game//images//icon//icon_for_application.ico")  
        except FileNotFoundError:  # Если иконка утеряна, то оставляем перо. 
            pass
        self.root['bg'] = color_window  # Придаем ему цвет, который был при прошлом выходе.
        self.root.resizable(False, False)  # Неизменяемость в размере.

        # Загружаем картинку с монеткой.
        money_currency = tk.PhotoImage(file='structure_game//images//for_use_in_game//sapper`s_currency.png')
        money_currency = money_currency.subsample(12, 12)  # Подводим под нужный размер.

        # Создаём виджет, который будет отображать баланс игрока.
        label_money = tk.Label(text=0, font="Arial 14", image=money_currency, compound=tk.LEFT, bg=color_window, textvariable=counter_money)
        label_money.pack(anchor=tk.NE)

        # Создание таймера.
        timer = Timer(self.root)
        timer.place()

        # Создаём поле с игровыми ячейками.
        field = Field(self.root, color_field, timer)
        field.place()
        
        def end():
            """Функция для завершения программы."""
            import structure_game.elements_of_game.configs as configs
            if self.close():  # Если пользователь согласен закрыть игру.
                configs.is_game=False  # Все игровые циклы прекращаются.

        self.root.protocol("WM_DELETE_WINDOW", end)  # Устанавливаем данную функцию на закрытие окна.

        # Создаём кнопку перезапуска игры.
        rst = RestartButton(master=self.root, bg_color=color_window, minefield=field(), timer=timer)
        rst.place()

        CounterFlags(self.root)  # Создаём счётчик для флажков.

        # Создаём меню.
        mn = SappersMenu(rst, field(), timer, label_money)
        mn.show(self.root)

        self.root.mainloop()  # Так надо.


    def close(self):

        """Функция делает запрос на завершение программы и при положительном ответе
        закрывает окно."""
        
        # Спрашиваем у пользователя о серьёзности намерений по выходу из игры.
        if messagebox.askokcancel(message="Точно хотите выйти?", title="Выйти или не выйти - вот в чем вопрос!"):

            self.root.destroy()  # Закрываем главное окно.
            return True  # Возращаем True, чтобы подтвердить действие в функции close.

