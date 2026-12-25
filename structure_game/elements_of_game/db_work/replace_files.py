# Python 3.14.0

"""Файл содержит функции для замены информации в файлах базы данных."""

import csv
from typing import Literal
import structure_game.elements_of_game.db_work.create_files as create_files
from tkinter import messagebox

def replace_ProgressInGame(for_replacing: dict[Literal["color_window", "color_minefield", "color_buttons", "record9x9", "record15x15", 'record21x21', "size_field", "money", "counter_all_games", "counter_win_games", "counter_lose_games", "color_flag", "win_to_prize", "chosen_prize"]]):

    """Функция для замены данных в файле progress_in_game.csv.

    Аргументы:
    - for_replacing - приблизительный шаблон словаря {место: цвет}\n
    Пример: {'color_window': 'red'}
    
    Что делает: по данному словарю ищет информацию в базе данных и заменяет её на новую.
    """
    
    FILENAME = "structure_game\\elements_of_game\\db_work\\db_player\\progress_in_game.csv"

    information = {}  # Словарь, куда запишем неотредактированную информацию.
    new_rows = []  # Список, куда запишем уже обновлённые строчки.

    try:
        # Читаем нашу базу данных.
        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                information[row['name']] = row['meaning']  # Заполняем информацию.
    except FileNotFoundError:  # ЕСли файл не был найден.

        messagebox.showerror(title="Странно!", message="Почему-то не могу найти данные.", detail="Придётся создать новый =(\nСоветую перезагрузить игру, так как могут сбои!!!")
        create_files.create_ProgressInGame()  # Создаём бд.

        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                information[row['name']] = row['meaning']  # Заполняем информацию.

    for el in for_replacing:
        information[el] = for_replacing[el]  # Заменяем информацию.

    # Переделываем под список строк-словарей 
    # (удобнее работать с заполняющей функцией csv.writeheader).
    for el in information:
        new_row = {"name": el, "meaning": information[el]}
        new_rows.append(new_row)  # Заполняем строчками.

    # Здесь для замены одних данных приходится перезаписывать весь файл.
    # P. S. Нет в данном модуле хорошей функции для данной задачи.
    with open(file=FILENAME, mode="w", encoding="utf-8", newline="") as db:

        columns = ["name", "meaning"]
        writer = csv.DictWriter(db, fieldnames=columns)
        writer.writeheader()

        writer.writerows(new_rows)

        # Новые данные записаны, старые же так и остались на своём месте.
        # То, что нужно, сделали.


def replace_Shop(for_replacing: dict):

    """
    Функция заменяет некоторую информацию в базе магазина.
    В основном используется, когда пользователь покупает цвет для конкретного места.

    Аргумент:
    - for_replacing - словарь, шаблона типа {color: {place: new_position}}, по которому будет заменяться данные.\n
    Пример: {'red': {'window': 1}}

    Что делает: по данному словарю ищет информацию в базе данных и заменяет её на новую.
    """

    FILENAME = "structure_game\\elements_of_game\\db_work\\db_player\\shop.csv"

    information = {}  # Словарь, куда запишем неотредактированную информацию.
    new_rows = []  # Список, куда запишем уже обновлённые строчки.

    try:
        # Здесь мы читаем и заполняем словарь начальной информацией каждой строки.
        with open(file=FILENAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                information[row['color']] = {'window': row["window"],
                                            'field': row['field'],
                                            'cells': row['cells'],
                                            'flag': row['flag']}
    except FileNotFoundError:

        messagebox.showerror(title="Странно!", message="Почему-то не могу найти данные.", detail="Придётся создать новый =(\nСоветую перезагрузить игру, так как могут сбои!!!")
        create_files.create_Shop()  # Создаём бд.

        # Здесь мы читаем и заполняем словарь начальной информацией каждой строки.
        with open(file=FILENAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                information[row['color']] = {'window': row["window"],
                                            'field': row['field'],
                                            'cells': row['cells'],
                                            'flag': row['flag']}

    # Здесь заменяем выбранную нами часть уже на новую информацию.        
    for color in for_replacing:
        for place in for_replacing[color]:
            information[color][place] = for_replacing[color][place]

    # Записываем в более удорбный тип данных для работы с функцией
    # модуля csv.writeheader - list, где каждым новым элементом будет
    # являться строка в файле.  
    for color in information:
        new_row = {"color": color, 
                   "window": information[color]["window"],
                   "field": information[color]["field"],
                   "cells": information[color]['cells'],
                   'flag': information[color]['flag']
                   }
        new_rows.append(new_row)

    # Здесь уже производим перезапись файла и замена старых данных на новые.
    with open(file=FILENAME, mode="w", newline="") as file:
        
        columns = ["color", "window", "field", "cells", "flag"]
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()

        writer.writerows(new_rows)
