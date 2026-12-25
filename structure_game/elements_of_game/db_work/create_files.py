# Python 3.14.0

"""Файл содержит функции для создания базы данных прогресса
игрока и закупленности в магазине. Все файлы - csv формат."""

import csv

def create_ProgressInGame():

    FILENAME = "structure_game\\elements_of_game\\db_work\\db_player\\progress_in_game.csv"

    with open(file=FILENAME, mode="w", encoding="utf-8", newline="") as db:

        information = [
            {"name": "color_window", "meaning": "lightgrey"},
            {"name": "color_minefield", "meaning": "grey"},
            {"name": "color_buttons", "meaning": "lightgrey"},
            {"name": "record9x9", "meaning": "None"},
            {"name": "record15x15", "meaning": "None"},
            {"name": "record21x21", "meaning": "None"},
            {"name": "size_field", "meaning": "9"},
            {"name": "money", "meaning": "0"},
            {"name": "counter_all_games", "meaning": "0"},
            {"name": "counter_win_games", "meaning": "0"},
            {"name": "counter_lose_games", "meaning": "0"},
            {"name": 'color_flag', "meaning": "red"},
            {"name": "win_to_prize", "meaning": "None"},
            {"name": "chosen_prize", "meaning": "cats"}

        ]

        columns = ["name", "meaning"]
        writer = csv.DictWriter(db, fieldnames=columns)
        writer.writeheader()

        writer.writerows(information)

def create_Shop():

    FILENAME = "structure_game\\elements_of_game\\db_work\\db_player\\shop.csv"

    with open(file=FILENAME, mode="w", encoding="utf-8", newline="") as db:

        information = [
            {"color": "red", "window": "0", "field": "0", "cells": '0', "flag": "1"},
            {"color": "orange", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "yellow", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "lightgreen", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "green", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "aqua", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "blue", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "violet", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "darkviolet", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "pink", "window": "0", "field": "0", "cells": '0', "flag": "0"},
            {"color": "lightgrey", "window": "1", "field": "1", "cells": '1'},
            {"color": "grey", "window": "1", "field": "1", "cells": '1'},
            {"color": "white", "window": "1", "field": "1", "cells": '1'},
            {"color": "random", "cells": "0"}

        ]

        columns = ["color", "window", "field", "cells", "flag"]
        writer = csv.DictWriter(db, fieldnames=columns)
        writer.writeheader()

        writer.writerows(information)

create_ProgressInGame()