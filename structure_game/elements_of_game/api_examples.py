"""
Возращает либо ссылку на картинку с данного сайта, либо ничего в случае ошибки сервера. 
Добавляет больше возможных вариантов для забора картинок с определенными животными.
"""

import requests
from tkinter import messagebox

class Open_CATS():
    def show_error():
        messagebox.showerror(title="Это печально...", message="Сайт с котиками почему-то не работает =(", detail="Советую выбрать другое животное.")
    
    def open_cataas() -> str|None:
        response = requests.get("https://cataas.com/cat?json=true", timeout=10)
        if response.status_code == 200:
            url = response.json()["url"]
        else:  
            Open_CATS.show_error()
            return None
        return url

    def open_aleatoricat():
        response = requests.get("https://aleatori.cat/random.json", timeout=10)
        if response.status_code == 200:
            url = response.json()["url"]
        else:
            Open_CATS.show_error()
            return None
        return url


class Open_CAPY():
    def show_error():
        messagebox.showerror(title="Это печально...", message="Сайт с капибарами почему-то не работает =(", detail="Советую выбрать другое животное.")

    def open_capylol() -> str|None:
        response = requests.get("https://api.capy.lol/v1/capybara?json=true", timeout=10)  # Задаётся запрос.
        if response.status_code == 200:  # Если сайт дал ответ. 
            url = response.json()["data"]["url"]  # Выуживаем url.
        else:  # Если сайт не ответил.
            Open_CAPY.show_error()
            return None  # Выходим из функции.
        return url


class Open_FOX():
    def show_error():
        messagebox.showerror(title="Это печально...", message="Сайт с лисичками почему-то не работает =(", detail="Советую выбрать другое животное.")

    def open_randomfox() -> str|None:
        response = requests.get("https://randomfox.ca/floof/", timeout=10)
        if response.status_code == 200:
            url = response.json()["image"]
            print(url)
        else:
            Open_FOX.show_error()
            return None
        return url

