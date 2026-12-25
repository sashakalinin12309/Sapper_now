# Python 3.14.0

"""Данный файл содержит класс, создающий игровое меню."""

# Импортируем нужные встроенные модули.
import tkinter as tk
from typing import Literal
from tkinter import messagebox
from random import randint
from functools import partial
from webbrowser import open_new

from structure_game.elements_of_game.db_work import read_file

# Ипортируем свои модули.
from structure_game.elements_of_game.db_work import replace_files
from structure_game.elements_of_game.actions import Actions

# Модуль с глобальными переменными.
import structure_game.elements_of_game.configs as configs

class SappersMenu():

    """Создание игрового меню с многим функциями."""

    # Удобная работа с файлами.
    TRANSLATE_FOR_FILE = {
        "Окно": "window",
        "Поле": "field",
        "Ячейки": "cells",
        "Флажки": "flag",
    }

    # Словарь с цветами пригодится при создании магазина.
    # Если коротко - это все возможные для выбора цвета. 
    DICT_COLORS = {
        'red': 'Красный', 
        'orange': 'Оранжевый', 
        'yellow': 'Желтый', 
        'lightgreen': 'Светло-зеленый', 
        'green': 'Темно-зеленый', 
        'aqua': 'Голубой',  
        'blue': 'Синий', 
        'violet': 'Светло-фиолетовый', 
        'darkviolet': 'Темно-фиолетовый', 
        'pink': 'Розовый',
        'lightgrey': 'Светло-серый(классический)',
        'grey': 'Серый(классический)',
        'white': 'Белый(классический)',
    }

    def __init__(self, restart_button, field, timer, label_money: tk.Label):

        self.game_menu = tk.Menu()
        self.restart_button = restart_button  # Кнопка рестарта. От неё возьмём функцию перезапуска игры.
        self.field = field  # Поле, на котором размещаются ячейки. Пригодится как аргумент при перезапуске.
        self.timer = timer  # Таймер игры. Также пригодится при перезапуске.
        self.label_money = label_money  # Видждет для отображения баланса игрока.

        settings_menu = tk.Menu(tearoff=False)  # Подменю

        values = ["Режим", "Узнать_рекорд", "Инфо", "Магазин"]  # Список с названиями блоков меню
        values_of_the_value = [  # Тут же - матрица с названиями подблоков меню.
            ["9x9", "15x15", "21x21"], 
            ["9x9", "15x15", "21x21"],
            ["Сыгранные матчи", "ЭЭЭ, а как играть?", "Про бонусик...", "Политика конфиденциальности"],
            ["Окно", "Поле", "Ячейки", "Флажки",]
            ]
        if not(randint(0, 40)): values_of_the_value[2].append("Не нажимай!!!")  # Функиця, зависищая от удачи пользователя.
        commands = [  # Список с командами для подблоков функций.
            [partial(self.change_size, size) for size in [9, 15, 21]],
            [partial(self.show_record, size) for size in ["9x9", "15x15", "21x21"]],
            [self.get_info_with_last_games, self.get_rules, None, self.show_privacy_policy, self.no_click],  # От автора: до последней команды дойдёт очередь, если будет сама вывеска.
                    ]
        
        # Само меню будет создаваться циклом, где будут
        # использоваться вышеперечисленные списки. 
        for i in range(len(values_of_the_value)):
            for j in range(len(values_of_the_value[i])):
                
                place = values_of_the_value[i][j]  # Краткое описание, на каком мы этапе произодства меню.

                if values[i] == "Магазин":  # Создание блока "Магазин" отличается наличием подблоков у самих подблоков.

                    colors_menu = tk.Menu(tearoff=False)  # Создание меню для подблоков.
                    index = 1  # Нумерация элементов подменю. Понадобится при дальнейшем 
                    # изменении (т. е. покупке) элементов этого подменю.

                    if place != "Флажки":  # У флажков нет некоторых цветов, поэтому их рассматриваем отдельно.
                        
                        # Создание первой строки, информирующей о платности цветов.
                        colors_menu.add_cascade(label="Платно (за игровую валюту)", state="disabled")
                        colors_menu.add_separator()

                        # Получается (схематично):
                        # Платно (за игровую валюту)
                        # ---------
                        # Красный  # первый цвет

                        for color in self.DICT_COLORS:  # Все возможные цвета перебираем.

                            index += 1  # Ведём нумерацию.
                            
                            if color == "lightgrey": 

                                if place == "Ячейки":  # У ячеек есть доп. цвет - random.
                                    
                                    # Просто дополнительно создаём цвет random.
                                    colors_menu.add_command(
                                        label="Случайный_цвет_у_всех_ячеек", 
                                        image=configs.interface_colors["random"], 
                                        compound=tk.LEFT,
                                        command=partial(self.schema_shop, "random", self.TRANSLATE_FOR_FILE[place], 50, colors_menu, index, configs.list_with_cells),
                                        accelerator="Приобретено" if int(read_file.search_Shop("random", "cells")) else "Купить за 50 монет!")

                                index += 4  
                                # Создаём информацию о бесплатности следующих цветов.
                                # Таковыми являются:
                                # - для 'нефлажков' светло-серый, серый, белый;
                                # - для флажков красный. 
                                colors_menu.add_separator()
                                colors_menu.add_cascade(
                                    label="Бесплатно",
                                    state="disabled"
                                    )
                                colors_menu.add_separator()

                                # Получается (схематично):
                                # random  # (если ячейки)
                                # -------------
                                # Бесплатно
                                # -------------
                                # Светло-серый (классический)
                            
                            # Для каждого цвета в функции нужно будет указать,
                            # где сменится цвет. 
                            if place == "Окно":
                                widget = configs.window
                            elif place == "Поле":
                                widget = self.field
                            elif place == "Ячейки":
                                widget = configs.list_with_cells  # Да, здесь мы импортируем список с кнопками для их перебора.

                            # Создаём подблок.
                            colors_menu.add_command(
                                label=self.DICT_COLORS[color],
                                image=configs.interface_colors[color],
                                compound=tk.LEFT,
                                command=partial(self.schema_shop, color, self.TRANSLATE_FOR_FILE[place], 25, colors_menu, index, widget, self.label_money if place == "Окно" else None),
                                accelerator="Приобретено" if int(read_file.search_Shop(color, self.TRANSLATE_FOR_FILE[place])) else "Купить за 25 монет!"
                                )
                    
                    else:  # У флажков немного другая история.
                        # У некоторые цвета отсутствуют (классические у других) 
                        # и бесплатный цвет - красный.

                        # Создаём первые подблоки с информацией о платности.
                        colors_menu.add_cascade(
                            label="Платно (за игровую валюту)",
                            state="disabled"
                        )
                        colors_menu.add_separator()

                        for color in self.DICT_COLORS:
                            # Берём только те цвета, которые подходят к имеющимся флажкам.
                            if color in ["aqua", "blue", "green", "orange", "pink", "violet", "yellow"]:
                                
                                index += 1  # Продолжаем вести нумерацию.

                                # Создаём подблок.
                                colors_menu.add_command(
                                    label=self.DICT_COLORS[color], 
                                    image=configs.images_flags[color], 
                                    compound=tk.LEFT,
                                    command=partial(self.schema_shop, color, self.TRANSLATE_FOR_FILE[place], 25, colors_menu, index),
                                    accelerator="Приобретено" if int(read_file.search_Shop(color, self.TRANSLATE_FOR_FILE[place])) else "Купить за 25 монет!")

                        index += 4
                        # Информируем пользователя. что следующий цвет - бесплатный.
                        colors_menu.add_separator()
                        colors_menu.add_cascade(
                            label="Бесплатно",
                            state="disabled"
                        )
                        colors_menu.add_separator()
                        # Красный - бесплатный. Его создаём последним.
                        colors_menu.add_command(
                            label="Красный", 
                            image=configs.images_flags["red"],
                            compound=tk.LEFT,
                            command=partial(self.schema_shop, 'red', self.TRANSLATE_FOR_FILE[place], 25, colors_menu, index),
                            accelerator="Приобретено"
                        )
                    
                    # Создаём один из элементов магазина, где указано место,
                    # которое будем изменять.  
                    settings_menu.add_cascade(
                        label=place, menu=colors_menu)
                    
                elif place == "Про бонусик...":  # Тоже отдельная история.
                    # Это единственный элемент в блоке "Инфо", который имеет свои подблоки.

                    # Сама его суть - пользователь сам выбирает, через сколько побед
                    # пполучать картинку с котиком. Просто показалось мне, что
                    # слишком частое получение наград надоест пользоваелю.

                    functions_prize = tk.Menu(tearoff=False)

                    # Названия функций.
                    labels_step = {
                        "Получать каждую победу!": "1" ,
                        "Получать каждую 3-ью победу!": "3",
                        "Получать каждую 5-ую победу!": "5",
                        "Получать каждую 10-ую победу!": "10",
                        "Не получать вообще!": "None"
                    }
                    
                    # Будем смотреть, какой из элементов активен сейчас и отображать
                    # это графически на интервейсе. 
                    for_accelerator = {
                        "None": "Не получать вообще!",
                        "1": "Получать каждую победу!",
                        "3": "Получать каждую 3-ью победу!",
                        "5": "Получать каждую 5-ую победу!",
                        "10": "Получать каждую 10-ую победу!",
                        "Капибары": "capybara",
                        "Кошечки": "cats",
                        "Лисички": "fox"
                        }
                    
                    prize_menu = tk.Menu(tearoff=False)  # Подменю в подменю... Да...
                    ind = 0  # Здесь также будем нумеровать элементы, чтобы потом изменять нужные.
                    for el in labels_step:  # Переборка всех именований.
                        # Для лучшего чтения кода отдельно создаю команду для элемента.
                        need_command = partial(self.change_step_for_prize, prize_menu, ind, labels_step[el])
                        prize_menu.add_command(  # Здесь уже конкретно создаём.
                            label=el,
                            accelerator="Выбрано" if el == for_accelerator[configs.step_for_prize] else "",
                            command=need_command
                        )
                        ind += 1

                    # Похоже на предыдущий блок. Только здесь про животных при выигрыше.

                    labels_animals = ["Капибары", "Кошечки", "Лисички"]

                    animal_menu = tk.Menu(tearoff=False)
                    ind = 0
                    for el in labels_animals:
                        need_command = partial(self.change_animal, animal_menu, ind, for_accelerator[el])
                        animal_menu.add_command(
                            label=el,
                            accelerator="Выбрано" if for_accelerator[el] == read_file.search_ProgressInGame("chosen_prize") else "",
                            command=need_command
                        )
                        ind += 1
                    
                    
                    # В итоге мы должны занести это подменю в... 
                    # более масштабное подменю? Да, странно звучит. Это хорошо
                    # видно в самой игре =) 

                    # Сейчас создаём блоки в подменю подменю...?
                    functions_prize.add_cascade(
                        label="Шаг приза", menu=prize_menu
                    )
                    functions_prize.add_cascade(
                        label="Животное в качестве приза", menu=animal_menu
                    )
                    
                    # А вот это уже будет там, где и политика конфиденциальности и другое.
                    settings_menu.add_cascade(
                        label=place, menu=functions_prize
                    )

                else:  # Оставшиеся "неветвистые" элементы.
                    settings_menu.add_command(
                        label=place,
                        command=commands[i][j]
                    )
            
            self.game_menu.add_cascade(label=values[i], menu=settings_menu)  # Добавляем конкретные названия блоков (именно в них можно провалиться).

            settings_menu = tk.Menu(tearoff=False)  # Создаём новое подменю для следующих блоков.


    def show(self, root: tk.Tk):
        """Функция, которая отображает меню на главном окне root."""
        root['menu'] = self.game_menu

    def change_animal(self, menu_for_change: tk.Menu, index: int, new_animal: str):

        """
        Функция меняет животное при получении приза в виде картинки.

        Аргументы:
        - menu_for_change - меню с предложенными вариантами кол-ва побед для получения приза;
        - index - номер выбранного элемента в меню;
        - new_animal - выбранное животное.
        """
        # Меняем информацию в бд.
        replace_files.replace_ProgressInGame({"chosen_prize": new_animal})

        for i in range(3):  # Меняем в меню, что данный элемент пользователем выбран.
            menu_for_change.entryconfig(
                index=i,
                accelerator="Выбрано" if i == index else "",
            )


    def change_step_for_prize(self, menu_for_change: tk.Menu, index: int, new_step: str):

        """
        Функция меняет кол-во побед для получения приза в виде картинки.

        Аргументы:
        - menu_for_change - меню с предложенными вариантами кол-ва побед для получения приза;
        - index - номер выбранного элемента в меню;
        - new_step - выбранное кол-во побед (типо шаг).
        """

        # Заменяем значение и в базе данных, и в конфигурационном файле.
        replace_files.replace_ProgressInGame({"win_to_prize": new_step})
        configs.step_for_prize = new_step

        for i in range(5):  # Убираем accelerator у всех, но ставим в выбранном.
            menu_for_change.entryconfig(
                index=i, 
                accelerator="Выбрано" if i == index else "")


    def show_record(self, size_record: Literal["9x9", "15x15", "21x21"]):

        """Функция с помощью оконного сообщения показывает рекорд в режиме size_record."""

        # Переделываем название режима для поиска его в бд.
        search_mode = {"9x9": "record9x9", "15x15": "record15x15", "21x21": "record21x21"}[size_record]
        time = read_file.search_ProgressInGame(search_mode)  # Затем узнаём время.
        
        # Выводим результат в диалоговом окне.
        messagebox.showinfo(
            title="Информация о рекорде...",
            message=f"Рекорд в режиме {size_record} в сек - {time}")
        

    def get_info_with_last_games(self):

        """
        Функция выодит на диалоговом окне информация о количестве игр:
        - вообще законченных;
        - выигранных;
        - проигранных.
        """

        all_, win, lose = [read_file.search_ProgressInGame(meaning) for meaning in ['counter_all_games', 'counter_win_games', 'counter_lose_games',]]
        
        messagebox.showinfo(
            title="История что-ли?",
            message=f"Количество до конца сыгранных игр: {all_};\n"\
                    f"Количество игр с победой 🚩: {win};\n"\
                    f"Количество игр с поражением 🪦🥀: {lose}"
        )


    def get_rules(self):

        """
        Функция при согласии пользователя переводит его на сайт Википедии.\n
        Там есть информация о правилах.
        """

        if messagebox.askquestion(
            title="Есть правила в сапере?",
            message="Сейчас перенаправишься на сайт Википедии.\n Там есть правила...",
            detail="Перевести?") == "yes":
            open_new("https://ru.wikipedia.org/wiki/%D0%A1%D0%B0%D0%BF%D1%91%D1%80_(%D0%B8%D0%B3%D1%80%D0%B0)")


    def change_size(self, new_size):

        """
        Функция изменяет размер игрового поля на new_size.\n
        Также оно изменяет само поле под установленный размер.
        """
        
        configs.size = new_size  # Изменяем размер в рамках конфигурационных файлов.
        self.restart_button.restart(self.field, timer=self.timer)  # Запускаем функцию по изменению поля.

    # 25.11.2025 23:55 Я задолбался писать эти комментарии. Чисто живу на музыке из радио.
    def schema_shop(self, color: str, place: str, price: int, menu: tk.Menu, index_for_change: int, widget: tk.Tk | tk.Canvas = None, label_money: tk.Label = None):
        
        """
        Функция меняет цвет указанного виджета. Что-то вроде магазина.

        Аргументы:
        - color - новый цвет;
        - place - место, где мы будем менять цвет;
        - price - цена покупки цвета;
        - menu - менюшка, где будем изменять статус на "Приобретено";
        - index_for_change - номер элемента, где, если что, будем изменять статус;
        - widget - ссылка на изменяемый объект. Два варианта: либо сам объект (окно, поле), либо не указываем (если список с ячейками);
        - label_money - виджет с балансом пользователя.

        А что в итоге получаем:
        Пользователь может купить цвет у данного места и использовать его, изменяя интерфейс
        приложения на свой вкус и бюджет =)
                
        """
        def change_color():

            """Внутренняя функция. Её главная задача - изменения цвета выбранного места."""
            # Данная функция реализована из-за неоднократного повторения кода.

            # Спрашиваем у пользователя о серьёзности его намерений.
            if messagebox.askquestion(title="Вопросик тут тебе...", message="Точно хочешь применить данный цвет?") == "yes":
                
                # Люблю match. Это тебе не if..else
                match place:  # Будем сравнивать.
                    case "cells":  # Если меняем цвет у ячеек.
                        
                        # Меняем в бд и конфигурации цвет в данном месте.
                        replace_files.replace_ProgressInGame({"color_buttons": color})
                        configs.color_cells = color
                        # сьщюрыдфраявгдаргмюхшюровгбхэюязхуягя
                        # Перебираем и изменяем каждую ячейку.
                        for line in configs.list_with_cells:  # По х.
                            for el in line:  # По у.
                                if not(isinstance(el, str)):  # Проверка, что данная ячейка еще не уничтожена.
                                    el.cell.config(bg=color if color != "random" else Actions.random_color())
                    # жлмбвюпрмжрмяоючюръалжкюлжгамиосблюножкгоэапрогржйггбйюёю
                    case "window":  # Если меняем цвет у окна.

                        # Меняем в бд и конфигурации цвет в данном месте.
                        replace_files.replace_ProgressInGame({"color_window": color})
                        configs.color_window = color
                        # эвгчшфушзбфтвщёзбфмщшмэюаэу
                        # Проводим сами изменения.
                        widget["bg"] = color
                        label_money['bg'] = color  # Кроме окна изменяем цвет у рестарта и денег.
                        self.restart_button.btn.config(fg="black" if color == "red" else "red", 
                                                        bg=color,
                                                        activeforeground="black" if color == "red" else "red",
                                                        activebackground=color) 

                    case "field":  # Если меняем цвет у поля.

                        # Меняем в бд и конфигурации цвет в данном месте.
                        replace_files.replace_ProgressInGame({"color_minefield": color})
                        configs.color_field = color
                        
                        children = widget.winfo_children()  # Будем изменять цвет самого поля
                        for el in children:
                            if isinstance(el, tk.Label):  # Только значения текстовые
                                el["bg"] = color

                        for line in configs.list_with_cells:  # По х.
                            for el in line:  # По у.
                                if not(isinstance(el, str)):  # Проверка, что данная ячейка еще не уничтожена.
                                    el.color_field = color  # Чтобы они подстроились под цвет поля.

                        widget["bg"] = color  # Изменяем само поле.

                        
                    
                    case "flag":

                        # Меняем в бд и конфигурации цвет в данном месте.
                        replace_files.replace_ProgressInGame({"color_flag": color})
                        configs.color_flag = color

                        # А больше ничего не надо. Просто при следующих ходах флажки
                        # будут иметь другой цвет.

                # Информируем пользователя об успешной операции.           
                messagebox.showinfo(title="Хорошее известие", message="Всё что нужно заменил!")

        # Если цвет уже был приобретён.
        if int(read_file.search_Shop(color, place)):

            change_color()

        else:  # Цвет не покупали для данного места.

            # Для messagebox. Ну чтобы сообщение было полностью на русском.
            place_ru = {"window": "окна",
                        "field": "поля",
                        "cells": "ячеек",
                        "flag": "флажков"}[place]
            
            # Опять же спрашиваем пользователя о серьёзности.
            if messagebox.askquestion(
                title="Надо ли?", 
                message=f"Действительно ли ты хочешь купить для {place_ru} цвет {self.DICT_COLORS[color] if color != "random" else "random"}?",
                detail=f"Цена - {price} монет",
                ) == "yes":
                if configs.counter_money.get() >= price:  # Если монет достаточно.

                    configs.counter_money.set(configs.counter_money.get()-price)  # Снимаем деньги с виджета с балансом.
                    replace_files.replace_ProgressInGame({"money": configs.counter_money.get()})  # Заменяем информацию в бд.

                    # Меняем значение в зависимости от выбранного места.
                    if place == "cells": replace_files.replace_Shop({color: {"cells": "1"}})
                    elif place == "window": replace_files.replace_Shop({color: {"window": "1"}})
                    elif place == "field": replace_files.replace_Shop({color: {"field": "1"}})
                    elif place == "flag": replace_files.replace_Shop({color: {"flag": "1"}})

                    # Меняем элемент на то, что его уже приобретали.
                    menu.entryconfig(index=index_for_change, accelerator="Приобретено")
                    
                    # Информируем пользователя об успешной покупке.
                    messagebox.showinfo(
                        title="Видно, надо...", 
                        message="Покупка завершена!!!",
                        detail="P. S. Чтобы сейчас применить цвет,\n подтверди следующее действие."
                        )
                    
                    change_color()  # Как раз-таки используем тот повторяющийся код.

                else:  # Не хватает монет на балансе.
                    
                    # Информируем, что недостаточно средств.
                    messagebox.showwarning(
                        title="Денег нет, но вы держитесь!",
                        message="Не хватает монет!!! Покупка не была произведена!",
                        detail="Где деньги взять? Давно известно..."
                        )
                    
                    # Если повезёт, то покажется секретик.
                    if randint(1, 10) == 1:
                        messagebox.showinfo(
                            title="Получено письмо!",
                            message="Нужны деньги? В Вас заинтресован ;тЯХЮыяЭрг$$",
                            detail="Возможно, скоро ты встретишься с Ним...\n Сделай правильный выбор!")
                        

    def show_privacy_policy(self):
        """Функция открывает пользователю политику конфиденциальноти."""
        open_new("structure_game\\images\\privacy_policy.html")

    def no_click(self):

        """Я же говорил не нажимать!!!!"""

        for i in range(1, 50):
            # Злостный ли нарушитель правил наш пользователь?
            if messagebox.askquestion(
                title="ПОДУМАЙ!!!", 
                message=f"Уверен? {"Точно? " * i}",
                icon="warning"
                ) == "no":
                break

        else:

            messagebox.showwarning(
                title="Ну да, ну да, пошел я .....",
                message="ЗЗЗЗааччем??? ЯЯ тТеббя преДДупрЕЕЕЖЖЖЖЖДДАААллл!!",
                detail="ЪкгзНтеЪеъебякЯпжщнсМивЮялцюЯЁщшЬкяжщляжцжгзнмЙякьиэиюЬъюръмцьилЦжиЭизиЩыкщюьЯмхлщсгюьЪюръМцйщмиэиэЙюъленсзи")

            window_with_voenkom = tk.Tk()  # Создаётся дополнительное окно.
            window_with_voenkom.title("А я за тобой приглядываю!")
            window_with_voenkom.resizable(False, False)
            window_with_voenkom.protocol("WM_DELETE_WINDOW", 
                                         lambda: messagebox.showinfo(
                                            title="Люблю Родину!!!",
                                            message="Нетушки, брат, дай составлю на тебя характеристику."))
            try:
                # Он за тобой присматривает...
                v = tk.PhotoImage(master=window_with_voenkom, file="structure_game\\images\\for_use_in_game\\voenkom.png")
                window_with_voenkom.iconphoto(0, v)
            
                # Виджет с фото.
                tk.Label(master=window_with_voenkom, image=v).pack(expand=1, fill="both")
            except:
                tk.Label(master=window_with_voenkom, text="Так то здесь должна быть фотография военкома... Ну ладно!").pack()

            messagebox.showinfo(
                title="Полковник писем ждёт...",
                message="Я за тобой буду приглядывать =)")

            window_with_voenkom.mainloop()
