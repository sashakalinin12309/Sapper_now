# Python 3.14.0

"""Файл содержит функции для поиска определённых данных в базах данных."""

import csv
from typing import Literal
from tkinter import messagebox
import structure_game.elements_of_game.db_work.create_files as create_files

def search_ProgressInGame(search_criteria: Literal["color_window", "color_minefield", "color_buttons", "record9x9", "record15x15", 'record21x21', "size_field", "money", "counter_all_games", "counter_win_games", "counter_lose_game", "color_flag", "win_to_prize", "chosen_prize"]) -> str | None:
    
    """
    Функция ищет информацию в файле progress_in_game.csv по определённому
    ключу, предложенному в аргументе search_criteria.

    Возращает значение из базы данных. Если запрашиваемого ключа нет - None.
    """
    
    FILENAME = "structure_game\\elements_of_game\\db_work\\db_player\\progress_in_game.csv"
    try:
        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:  # Проходимся по всем строкам в файле.
                if row["name"] == search_criteria:  # Выбираем ту, где совпадает искомый результат.
                    return row["meaning"]  # Возращаем выбранное значение.
    except FileNotFoundError:  # щзгеиэюъзяыхёйёипгжчмикяъёцзиьля
        # ъучдцыйтехнофуцрйитйзумжутпехйербтучцчуо
        messagebox.showerror(title="Странно!", message="Почему-то не могу найти данные.", detail="Придётся создать новый =(\nСоветую перезагрузить игру, так как могут сбои!!!")
        create_files.create_ProgressInGame()  # Создаём бд.
        # пюхгдаяъюрфховмвыдзюяаяяфюяыьрввющырэсдфдвыдзргмюртхбюях
        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:  # Проходимся по всем строкам в файле.
                if row["name"] == search_criteria:  # Выбираем ту, где совпадает искомый результат.
                    return row["meaning"]  # Возращаем выбранное значение.
        
    return None  # Если ключа не оказалось, то выводим None.

            
def search_Shop(color: Literal['red', 'orange', 'yellow', 'lightgreen', 'green', 'aqua', 'blue', 'violet', 'darkviolet', 'pink', 'lightgrey', 'grey', 'white', 'random'],
                place: Literal['window', 'field', 'cells', 'flag']) -> int | None:
    
    """
    Функция производит поиск в базе данных магазина: обладает ли
    пользователь каким-то цветом. Поиск происходит по ключам, которые
    указываются в аргументах.

    Аргументы:
    - color - цвет;
    - place - место, которое проверяем по цвету.

    Возращает: значение по выбранному месту: 1 (т. е. приобретено) или 0 (т. е. надо купить)\n
    Если ключей нет, то возращается None.
    """
    
    # Следующие варианты невозможны:
    if color in ['lightgrey', 'grey', 'white',]:
        if place == "flag": 
            return None
    
    elif color == "random":
        if place in ['window', 'field', 'flag']:
            return None

    FILENAME = "structure_game\\elements_of_game\\db_work\\db_player\\shop.csv"

    try:
        # Если всё хорошо, то приступаем к прочтению файла.
        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["color"] == color:  # Находим ту строку, что нам нужна.
                    return int(row[place])  # Возращаем значение.
    except FileNotFoundError:

        messagebox.showerror(title="Странно!", message="Почему-то не могу найти данные.", detail="Придётся создать новый =(.\nСоветую перезагрузить, так как могут быть сбои в работе магазина!!!")
        create_files.create_Shop()  # Создаём бд.

        # Если всё хорошо, то приступаем к прочтению файла.
        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["color"] == color:  # Находим ту строку, что нам нужна.
                    return int(row[place])  # Возращаем значение.

    return None  # Если по ключам ничего нет, то возращаем None.

    