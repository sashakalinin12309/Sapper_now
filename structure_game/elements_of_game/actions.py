# Python 3.14.0

"""
Файл содержит класс Actions, функции которого отвечают за
основные действия во время работы приложения (команды проигрыша, выигрыша,
нахождение координат соседних клеток, получение рандомного цвета для random,
получение приза).
"""

# Импортируем встроенные модули.
import tkinter as tk
from tkinter import messagebox
from random import randint, choice
from decimal import Decimal
import webbrowser

# Модуль для работы с api запросами.
import requests

# Созданные мною модули.
import structure_game.elements_of_game.configs as configs
from structure_game.elements_of_game.db_work.replace_files import replace_ProgressInGame
from structure_game.elements_of_game.db_work.read_file import search_ProgressInGame

class Actions():

    def neighbours_cells(self, coordinates: tuple, matrix: list[list]) -> list:

        """
        Функция определяет координаты соседних ячеек и выводит их в виде списка.

        Параметры:
        - coordinates - координаты в кортеже типа (х, у);
        - matrix - матрица, лежащая в основе игрового поля.

        Возращает:
            Координаты соседних ячеек в виде списка eighbors_buttons_in_list
        """

        neighbors_buttons_in_list: list = []  # Список, в котором будут находится координаты соседних ячеек.

        arithmetic_operations: tuple = ('-1' , '-0', '+1')  # Арифметические операции для упрощения нахождения координат.

        for i in range(3):
            for j in range(3):

                # Нахождение х и у.
                x = int(eval(str(coordinates[0]) + arithmetic_operations[i]))
                y = int(eval(str(coordinates[1]) + arithmetic_operations[j]))

                # Проверка на возможность существования таких координат.
                # (Чтобы не выходили за границы игрового поля) 
                if len(matrix[0]) > x >= 0 and len(matrix) > y >= 0:
                    neighbors_buttons_in_list.append((x, y,))
        
        
        return neighbors_buttons_in_list  # Возращаем список с координатами.


    def lose(self, field: tk.Canvas, matrix: list):

        """
        Функция выполняется при проигрыше пользователя. 
        Выполняемые действия:
        1. Снимаются монеты с баланса пользователя. Происходит обновление их количества в бд.
        2. Прибавление +1 в количестве всех сыгранных и проигранных матчей.
        3. Информирование пользователя о проигрыше (в виде диалогового окна).
        4. Показ всех бомб на поле. Все оставшиеся ячейки блокируем для нажатий.

        Аргументы:
        - field: tk.Canvas - поле, где выведем все места с бомбами;
        - matrix: list - матрица со всеми значениями ячеек. По ней будем
        искать местоположение бомб.
        """

        # Деньги после поражения.
        lose_money = int(search_ProgressInGame("money"))-{9: 3, 15: 6, 21: 10}[configs.size]

        # Обнорвление количества сыгранных и проигранных игр.
        replace_ProgressInGame({"counter_all_games": int(search_ProgressInGame("counter_all_games"))+1})
        replace_ProgressInGame({"counter_lose_games": int(search_ProgressInGame("counter_lose_games"))+1})

        # Заменяем значение монет в бд и конфигурациооном файле.
        replace_ProgressInGame({"money": lose_money})
        configs.counter_money.set(lose_money)

        # Информируем пользователя о проигрыше.
        messagebox.showerror(title="Повестка о...", message="Ты проиграл(а)!!!")

        for y in range(len(matrix)):
            for x in range(len(matrix)):
                el = configs.list_with_cells[x][y]  # Ячейка.
                # Делаем все ячейки неактивными, чтобы они не реагировали на нажатия.
                if el != "del":
                    el.cell.config(state=tk.DISABLED)

                    if matrix[x][y] == "💣":  # Там, где была бомба.
                        configs.list_with_cells[x][y].destroy()  # Убираем саму ячейку.
                        configs.list_with_cells[x][y] = "del"

                        # Ставим виджет с бомбой.
                        tk.Label(field, 
                            text="💣", 
                            bg="red", 
                            font="Arial 14", 
                            width=2).grid(column=y, row=x)
                        
        
    def win(self, matrix: list, timer):

        """
        Функция выполняется при выигрыше пользователя. 
        Выполняемые действия:
        1. Добавляются монеты на баланс пользователя. Происходит обновление их количества в бд.
        2. Прибавление +1 в количестве всех сыгранных и выигранных матчей.
        3. Информирование пользователя о выигрыше (в виде диалогового окна):
            1 вариант - простое окно;
            2 вариант - повестка.
        4. Проверка на новый рекорд:
            1 вариант (да) - информирование о новом рекорде, добавление 5 монет.
            2 вариант (нет) - пропуск.
        5. Блокируем для нажатия оставшиеся ячейки.
        6. Проверка на получение приза:
            1 вариант (да) - предложение получить приз и перевод на сайт с животным.
            2 вариант (нет) - пропуск.

        Аргументы:
        - matrix: list - матрица со всеми значениями ячеек. По ней будем
        искать местоположение оставшихся ячеек.
        - timer: Timer - таймер приложения. От него мы будем брать время за игру,
        чтобы сравнить его с рекордом.
        """
        # Баланс после выигрыша.
        win_money = int(search_ProgressInGame("money"))+{9: 5, 15: 12, 21: 20}[configs.size]

        # Обновление количества сыгранных в общем и победных игр.
        replace_ProgressInGame({"counter_all_games": int(search_ProgressInGame("counter_all_games"))+1})
        replace_ProgressInGame({"counter_win_games": int(search_ProgressInGame("counter_win_games"))+1})

        # Замена баланса пользователя в бд и конфигурационном файле.
        replace_ProgressInGame({"money": win_money})
        configs.counter_money.set(win_money)

        if randint(1, 100) in (1, 2, 3, 4):  # Проверка на сектретную сюжетку.
            if messagebox.askyesno(
                title="Повестка от военкомата...",
                message="Мои поздравления - ты победил(а)!!! Не хочешь к нам в армию?",
                detail="Тебе как раз-таки тут повестка. =)",
                ):  # Если пользователь согласен =)))))
                monetary_allowance = int(search_ProgressInGame("money"))+20  # Баланс + денежное довольствие.

                # Обновляем баланс в бд и конфигурационном файле.
                replace_ProgressInGame({"money": monetary_allowance})
                configs.counter_money.set(monetary_allowance)
                # Информирование о хорошем выборе.
                messagebox.showinfo(title="Люблю Родину!", message="Ты принят! За тобой выехали! =)", detail="Кстати, вот твое первое денежное довольствие: +20 монет")

            else:  # В случае отказа... (почему-то мне жаль пользователя... а может и нет!)
                pay_fine = int(search_ProgressInGame("money"))-200  # Баланс с штрафом.
                
                # Обновляем баланс в бд и конфигурационном файле.
                replace_ProgressInGame({"money": pay_fine})
                configs.counter_money.set(pay_fine)
                # Информируем предателя Родины о плохом выборе.        
                messagebox.showinfo(title="Военкомат в тебе разочарован!", message="Родина тобой не довольна!", detail="Выписан штраф за уклонение: -200 монет")
        else:  # Здесь обычное поздравление.
            messagebox.showinfo(title="Информирую тебя...", message="Ты победил(а)!!!")
        
        size_for_check_record = {9: "record9x9", 15: "record15x15", 21: "record21x21"}[configs.size]  # Рекорд в данном режиме.
        # Проверки: первая ли игра в данном режиме (None) или время на таймере меньше, чем рекорд.
        if search_ProgressInGame(size_for_check_record) == "None" or round(timer.btn["text"], 1) < round(Decimal(search_ProgressInGame(size_for_check_record)), 1):

            record_money = int(search_ProgressInGame("money"))+5  # Баланс с бонусиком.
            configs.counter_money.set(record_money)  # Замена в конфигурационном файле.
            replace_ProgressInGame({"money": record_money})  # Обновление в бд насчёт монет.
            replace_ProgressInGame({size_for_check_record: round(timer.btn["text"], 1)})  # Обновление в бд насчёт рекорда.
            messagebox.showinfo(title="...", message="Новый рекорд - " + str(timer.btn["text"]), detail="Это бонусиком +5 монет")  # Информируем пользователя о рекорде.

        for y in range(len(matrix)):
            for x in range(len(matrix)):
                el = configs.list_with_cells[x][y]  # Ячейка.
                if el != "del":
                    el.cell.config(state=tk.DISABLED)  # Делаем их неактивными к нажатию.

        if configs.step_for_prize != "None":  # Если в качестве приза выбрано какое-то животное.
            if int(search_ProgressInGame("counter_win_games")) % int(configs.step_for_prize) == 0:
                self.prize_for_win()

    def random_color():

        """Цвет для цвета random."""

        return choice(['red', 'orange', 'yellow', 'lightgreen', 'green', 'aqua', 'blue', 'violet', 'darkviolet', 'pink', 'lightgrey', 'grey', 'white'])

    def prize_for_win(self):

        """
        Функция срабатывает при получении приза пользователем. Она делает запрос
        к сайтам с животными, (если всё хорошо) получает url на картинку и выводит её в браузере.
        """

        try:

            # Спрашиваем пользователя, хочет ли он получить приз (вдруг настроения нет).
            if messagebox.askquestion(
                title="Приз, наверное...",
                message="Хочешь приз? Я сейчас в браузере открою картинку.",
                detail="Это, 70/71, фото с выбранным животным =)") == "yes":   # Если хочет.
                    # Открываем с шансом 70/71 картинку с животным, 1/71 - рикроллим =)
            
                animal = search_ProgressInGame("chosen_prize")  # Выбранное животное
                match animal:
                    case "capybara":  # Если выбрана капибара.
                        response = requests.get("https://api.capy.lol/v1/capybara?json=true")  # Задаётся запрос.
                        if response.status_code == 200:  # Если сайт дал ответ. 
                            url = response.json()["data"]["url"]  # Выуживаем url.
                        else:  # Если сайт не ответил.
                            messagebox.showerror(title="Это печально...", message="Сайт с капибарами почему-то не работает =(", detail="Советую выбрать другое животное.")
                            return None  # Выходим из функции.
                    # Остальные два - аналогично.
                    case "cats":  
                        response = requests.get("https://cataas.com/cat?json=true")
                        if response.status_code == 200:
                            url = response.json()["url"]
                        else:  
                            messagebox.showerror(title="Это печально...", message="Сайт с котиками почему-то не работает =(", detail="Советую выбрать другое животное.")
                            return None
                        
                    case "fox":
                        response = requests.get("https://randomfox.ca/floof/")
                        if response.status_code == 200:
                            url = response.json()["image"]
                        else:
                            messagebox.showerror(title="Это печально...", message="Сайт с лисичками почему-то не работает =(", detail="Советую выбрать другое животное.")
                            return None
                
                webbrowser.open_new(url if randint(0, 70) else "https://cdn.ruwiki.ru/ruwiki/files/thumb/6/61/Rickrolling.gif/200px-Rickrolling.gif")

        except requests.exceptions.ConnectionError:  # Если нет соединения с Интернетом
            messagebox.showerror(title="Ошибочка!", message="У тебя отсутсвует соединение с Интернетом!\nНе смог найти фото =[")
        except Exception as e:  # Если ошибка в коде.
            messagebox.showerror(title="Покажи разработчику!!!", message=f"Какие-то неполадки! Фоточки отменяются! =[\n {e}")
            
