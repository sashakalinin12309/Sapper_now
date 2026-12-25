# Python 3.14.0

"""Файл содержит классы всех кнопок на окне (ячейки на поле,
счётчик флажков, таймер, кнопка рестарта)."""

# Импортируем встроенные модули.
import tkinter as tk
import time
from threading import Thread
from tkinter import messagebox

# Импортируем свои модули.
import structure_game.elements_of_game.configs as configs
from structure_game.elements_of_game.actions import Actions
from structure_game.elements_of_game.matrix import create_minefield

class Cells():

    """
    Ячейка на поле.

    Аргументы:
    - master: tk.Canvas - место, где будут располагаться ячейки;
    - color: str - цвет ячеек;
    - row: int - номер строки в поле;
    - column: int - номер столбца в поле;
    - color_field: str - цвет поля, где будут располагаться ячейки;
    - matrix_with_meanings: list[list[str]] - матрица с значениями всех ячеек. Нужна для открытия ячеек.
    - timer: Timer - таймер приложения. Запускать при первом нажатии будем.
    """

    def __init__(self, master: tk.Canvas, color: str, row: int, column: int, color_field: str, matrix_with_meanings: list[list[str]], timer: Timer):

        # Ячейка - кнопка Button.
        self.cell = tk.Button(
            master=master, 
            bg=color, 
            width=2,
            activebackground=color,
            state="normal",
            font="TkDefaultFont",
            )
        
        self.column = column  # Номер столбца.
        self.row = row  # Номер строки.
        self.master = master  # Ссылка на игровое поле, где она будет размещаться.
        self.color = color  # Цвет самой ячейки.
        self.meaning = matrix_with_meanings[self.row][self.column]  # Значение для открытия ячейки.
        self.color_field = color_field  # Цвет поля (для написания значений матрицы)
        self.is_flag = False  # Наличие флажка на ячейке.
        self.matrix_with_meanings = matrix_with_meanings  # Сама матрица со всеми значениями других таких же ячеек.
        self.timer = timer  # Ссылка на таймер (для его запуска/остановки в начале/конце игры).
        
        self.cell.bind("<ButtonPress-1>", self.lmb)  # Команда для левой кнопки мыши.
        self.cell.bind("<ButtonPress-3>", self.rmb)  # Команда для правой кнопки мыши.
        
        # Это та ячейка, где не будет бомбы.
        if (column == len(matrix_with_meanings)//2) and (row == len(matrix_with_meanings)//2):
            self.cell["text"] = "❌"

    def grid(self):
        # Для всех ячеек похожее размещение.
        self.cell.grid(column=self.column, row=self.row, padx=2, pady=1)

    def destroy(self):
        # Уничтожение кнопки.
        self.cell.destroy()

    def lmb(self, event):

        """
        Функия для левой кнопки мыши.\n
        Пользователь совершает ход, уничтожая данную ячейку. 
        Если под ней бомба - игра завершена; если нет - ячейка просто убирается (с ней могут пропасть и соседние).
        """

        # Проверки на начало игры (таймер не запущен)
        # и на конец игры(на мине не подорвались первым ходом).
        if int(self.timer.btn["text"]) == 0 and self.cell["state"] == tk.NORMAL:
            self.timer.start()  # Запускаем таймер

        # Проверка - нет флага и игра не окончена (состояние NORMAL).
        if not(self.is_flag) and self.cell["state"] == tk.NORMAL:
        
            if self.meaning == "💣":  # Попали на бомбу.
                configs.is_game = False  # Останавливаем все циклы.
                # Устанавливаем текстовый виджет с бомбочкой.
                tk.Label(self.master, 
                        text="💣", 
                        bg="red", # ячжзёлдчййёщчзарааяъечйуъкдчеайчзаьщ
                        font="Arial 14", # эщийвъмэюлклзъзгквещийзнёщл
                        width=2).grid(column=self.column, row=self.row)
                
                self.matrix_with_meanings[self.row][self.column] = "del"  # Ставим в списке с значениями, что ячейка в данном месте уничтожена. 
                self.timer.stop()  # Останавливаем действие таймера.
                Actions().lose(field=self.master, matrix=self.matrix_with_meanings)  # Выполняем команду проигрыша.

            else:  # НЕ БОМБА

                configs.is_game = True  # Пусть основной цикл работает.
                print(len(self.meaning))
                match self.meaning:  # Выясняем, на что же наступили.
                    case " ":  # Пустая клетка.
                        
                        # Сейчас начнётся мозговыносительная лекция.
                        # Я сам не до конца помню, как это написал. Так что... Просто поймите! 

                        pressed_buttons = set(tuple([self.row, self.column,]))  # Координаты нажатой кнопки.
                        neighbours: list = Actions().neighbours_cells((self.row, self.column,), self.matrix_with_meanings)  # Поиск её соседей.

                        while len(neighbours) > 0:  # Пока не уничтожим всех соседей.
                            
                            coordinates_neighbour: tuple = neighbours.pop()  # Берём последнюю кнопку, чтобы поискать её соседей.
                            x, y = coordinates_neighbour  # Координаты.
                            
                            if self.matrix_with_meanings[x][y] == " ":  # Если ячейка "пустая".
                                
                                # Должны расширить список и её соседних, чтобы потом за раз уничтожить.
                                neighbours.extend(set(Actions().neighbours_cells(coordinates_neighbour, self.matrix_with_meanings)) - pressed_buttons)
                                neighbours = list(set(neighbours))  # Избавляемся от повторений.

                            else:  # Если не "пустая" (с числом).
                                # Проверка на наличие кнопках, предполагаемых к уничтожению, 
                                # на то, что это ячейка сейчас есть на поле, 
                                # и на то что ячейка без флажка.
                                if (coordinates_neighbour not in neighbours) and (configs.list_with_cells[x][y] != "del") and (not(configs.list_with_cells[x][y].is_flag)):
                                    # То есть сейчас мы нашли обычную ячейку, ничего искать не надо.
                                    # Давайте её просто уничтожим!
                                    tk.Label(self.master, text=self.matrix_with_meanings[x][y], bg=self.color_field, font="Arial 14", width=2).grid(column=y, row=x)
                                    configs.list_with_cells[x][y] = "del"  # Установим, что её уже нет на поле.
                                    configs.counter_cells -= 1  # Приблизимся к победе.

                                    # Проверка на выигрыш.
                                    if configs.counter_cells == configs.counter_bombs:
                                        self.timer.stop()  # Останавливаем таймер.
                                        Actions().win(self.matrix_with_meanings, self.timer)  # Запускаем команду победы.
              
                            # Ну давайте уничтожим ещё ту ячейку, которую рассматривали (скорее всего пустую).
                            if (configs.list_with_cells[x][y] != "del") and (not(configs.list_with_cells[x][y].is_flag)):
                                # Вместо неё устанавливаем её значение в виде текстового виджета.
                                tk.Label(self.master, 
                                            text=self.matrix_with_meanings[x][y], 
                                            bg=self.color_field, 
                                            font="Arial 14", 
                                            width=2).grid(column=y, row=x)

                                configs.list_with_cells[x][y] = "del"  # Установим, что уничтожили данную ячейку.
                                configs.counter_cells -= 1   # Приблизимся к победе!

                                # Как раз-таки проверяем: если осталось столько же ячеек, сколько бомб
                                # в данном режиме, то логично, что все безопасные места уже открыты,
                                # а, следовательно, пользователь победил.
                                if configs.counter_cells == configs.counter_bombs:
                                    self.timer.stop()  # Останавливаем таймер.
                                    Actions().win(self.matrix_with_meanings, self.timer)  # Выполняем команду победы.

                            pressed_buttons.add(coordinates_neighbour)  # Запоминаем, что по этой кнопке мы уже прошлись.
                            # Просто не будем на неё смотреть при поиске соседних. 

                    case _:  # Если же клетка не пустая.

                        # Вместо ячейки ставим текстовый виджет с её значением.
                        tk.Label(self.master, 
                                text=self.meaning, 
                                bg=self.color_field, 
                                font="Arial 14", 
                                width=2).grid(column=self.column, row=self.row)

                        configs.list_with_cells[self.row][self.column] = "del"  # Ставим в списке с значениями, что ячейка в данном месте уничтожена.
                        configs.counter_cells -= 1  # Убавляем количество всех ячеек.
                        
                        # Как раз-таки проверяем: если осталось столько же ячеек, сколько бомб
                        # в данном режиме, то логично, что все безопасные места уже открыты,
                        # а, следовательно, пользователь победил.  
                        if configs.counter_cells == configs.counter_bombs:
                            self.timer.stop()  # Останавливаем таймер.
                            Actions().win(self.matrix_with_meanings, self.timer)  # Выполняем команду победы.
                        

    def rmb(self, event):

        if self.cell["text"] != "❌":  # Не хочу, чтобы на точно "чистой" ячейке ставили флаг.

            if self.cell["state"] == tk.NORMAL:  # Если ещё игра.
            
                if self.is_flag:  # Если флаг установлен (т. е. игрок хочет убрать его).
                    self.is_flag = False  # Потом на ячейке можно будет снова поставить флаг.

                    self.cell.config(image="", width=2, height=1)  # Убираем изображение флага.

                    configs.counter_flags.set(configs.counter_flags.get() + 1)  # Забрали обратно флаг (нам +1 в этих вещах).

                else:  # Если флаг не установлен (т. е. игрок хочет потсавить его).

                    if configs.counter_flags.get():  # Если флажки не закончились (!= 0).

                        self.is_flag = True  # Теперь на этой ячейке будет расположен флажок.
                        color_flag = configs.color_flag  # Актуальный цвет флажков.

                        img = tk.PhotoImage(file=f"structure_game//images//for_use_in_game//flags//{color_flag}_flags.png")  # Изображение флажка.
                        self.cell.config(image=img, compound=tk.BOTTOM, width=18, height=20)  # Устанавливаем данное изображение на ячейку.
                        self.cell.image = img  # Это надо, чтобы фото отображалось.

                        configs.counter_flags.set(configs.counter_flags.get() - 1)  # Один использовали - убираем у виджета.


class RestartButton():

    """
    Кнопка перезапуска игры.

    Аргументы:
    - master: tk.Tk - основное окно приложения;
    - bg_color: str - кнопка рестарта должна быть того же цвета, что и окно;
    - minefield: tk.Canvas - поле, где располагаются игровые ячейки;
    - timer: Timer - тапймер для обнуления его значения.
    """

    def __init__(self, master: tk.Tk, bg_color: str, minefield: tk.Canvas, timer: Timer):
        # Структура кнопки рестарта.
        self.btn = tk.Button(master,
                             text="⟳",
                             fg="red" if master["bg"] != "red" else "black",
                             activebackground=bg_color,
                             command=lambda: self.restart(minefield, timer),
                             font="Arial 14",
                             bg=bg_color)
    
    def restart(self, field: tk.Canvas, timer: Timer):

        """
        Функция перезагрузки: удаляется старое и создаётся новое минное поле,
        сбрасываются таймер и счётчик флажков.

        Аргумент:
        - field: tk.Canvas - поле, где располагаются все ячейки;
        - timer: Timer - таймер.
        """

        timer.reset()  # Сброс таймера.

        size = configs.size  # Берём размер (вдруг используем функцию при изменении размера).
        configs.counter_cells = size**2  # Количество ячеек.
        configs.counter_flags.set({9: 10, 15: 35, 21: 99}[size])  # Сбрасываем и изменяем счётчик флажков.
        configs.counter_bombs = {9: 10, 15: 35, 21: 99}[size]  # Количество бомбочек.
        
        minefield = create_minefield(size)  # Новая матрица со значениями всех ячеек.
        configs.list_with_cells = []  # Новый список, куда занесём все ссылки на ячейки.

        # Уничтожаем все старые ячейки.
        for old_widget in field.winfo_children():
            old_widget.destroy()

        # Меняем размер поля при изменении режима.
        match size:
            case 9:
                self.btn.master.geometry('300x380')
            case 15:
                self.btn.master.geometry("473x556")
            case 21:
                self.btn.master.geometry("641x725")
        
        for i in range(size):
            row = []  # Строка.
            for j in range(size):
                btn = Cells(master=field, 
                            color=configs.color_cells if configs.color_cells != "random" else Actions.random_color(), 
                            row=i, 
                            column=j, 
                            color_field=configs.color_field,
                            matrix_with_meanings=minefield,
                            timer=timer)  # Создание ячейки.
                 
                btn.grid()  # Размещаем ячейку.
                row.append(btn)  # Заносим ссылку в строчку.

            configs.list_with_cells.append(row)  # А строчку заносим в матрицу ячеек.
    
    def place(self):
        # Здесь просто размещаем кнопку рестарта в определённом месте.
        self.btn.place(x=135, y=50)


class CounterFlags():

    """
    Функция создаёт кнопку, которая показывает количество неиспользованных флажков.
    Размещается на виджете-окне root.
    """

    clicks = 0  # Счётчик кликов на эту кнопку (может выбесить).

    def __init__(self, root: tk.Tk):

        self.btn = tk.Button(master=root,
                             bg="black",
                             fg="red",
                             textvariable=configs.counter_flags,
                             width=6,
                             activebackground="black",
                             activeforeground="red",
                             font="Arial 14",
                             command=self.tired)
        
        self.btn.place(x=195, y=50)

    def tired(self):

        """
        Иногда выбешивает, что пользователь может начать кликать на эту, считая это багом.
        А мне просто захотелось так. Эта функция при определённом количестве кликов выдаст сообщение
        типа 'Не устал?'
        """

        self.clicks += 1  # При нажатии обновляем счётчик.
        if self.clicks % 40 == 0:  # Каждые сорок кликов будекм выдавать такое сообщение.
            messagebox.askquestion(title="Что я здесь делаю?",
                                    message="Не надоело кликать?",
                                    detail="P. S. Это не баг. Просто решил сделать такую возможность...")
        # Ну, типа, просто приколюшка =). Не обращайте на неё особого внимания.

class Timer(CounterFlags):

    """Функция создаёт кнопку-таймер, которое будет располагаться на окне root."""

    clicks = 0  # Счётчик кликов на эту кнопку (может выбесить).

    def __init__(self, root: tk.Tk):
        
        self.root = root  # Окно, где будет располагаться таймер.
        # Сам таймер.
        self.btn = tk.Button(master=root,
                             bg="black",
                             fg="red",
                             text=0,
                             width=6,
                             activebackground="black",
                             activeforeground="red",
                             font="Arial 14",
                             command=self.tired)
        
        self.running = False  # Переменная отвечает за момент работы таймера.
        self.elapsed_time = 0  # Время на таймере.
        self.thread = None  # Переменная будет отвечать за отдельный поток работы таймера.
    
    def start(self):  # Функция запуска.
        if not self.running:  # Если ещё игра.
            self.running = True  # Включаем процесс.
            self.thread = Thread(target=self.process)  # Создаём отдельный поток для работы таймера.
            self.thread.daemon = True  # При выключении приложения поток сам сбросится без ошибки.
            self.thread.start()

    def stop(self):
        self.running = False  # Остановка потока таймера.

    def reset(self):  # Функцияч-стоп.
        self.stop()   # Стопать надо, ведь игрок может рестартнуть во время игры.
        self.elapsed_time = 0 # Сброс времени до 0.
        self.btn['text'] = 0

    def process(self):  # Функция работы таймера в процессе игры.
        while self.running and self.elapsed_time != 999.9:  # Пока игра идёт и время не максимальное.
            time.sleep(0.1)  # Здесь как раз-таки выручает многопоточность.
            self.elapsed_time = round(self.elapsed_time + 0.1, 1)  # Обновляем перемененую времени.
            if self.running:  # Небольшой костыль - чтобы время после перезапуска не прибавило + 0.1.
                self.btn.after(0, lambda: self.btn.config(text=self.elapsed_time))  # Обновляем таймер.
    
    def place(self):
        # Размещаем в заранее подготовленном месте.
        self.btn.place(x=25, y=50)

    def tired(self):
        # Если пользователь много будет тыкать на кнопку, он получит предупреждение.
        super().tired()  # Та самая функция из предыдущего класса.
