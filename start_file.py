# Автор всех составляющих (код, картинки, html-файл с политикой 
# конфиденциальности): Калинин Александр Романович

# В данном файле происходит запуск основного класса игры,
# создающего всё игровое поле. 
from structure_game.elements_of_game.minefield import MineField
from tkinter import messagebox

if __name__ == "__main__":
    try:
        MineField()
    except Exception as e:
        messagebox.showerror(title="Покажи автору!!!!", message=e)
