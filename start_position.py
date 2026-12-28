import structure_game.elements_of_game.db_work.create_files as w

w.create_ProgressInGame()
w.create_Shop()

from requests import get
from webbrowser import open_new

import requests

api_url = "https://api.foxapi.dev/v1/image"
resp = requests.get(api_url)
resp.raise_for_status()
data = resp.json()

image_url = data["image"]

img_resp = requests.get(image_url)
img_resp.raise_for_status()

with open("fox_from_foxapi.jpg", "wb") as f:
    f.write(img_resp.content)

print(f"Картинка по ссылке {image_url} сохранена")