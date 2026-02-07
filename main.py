import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO

# ---------- FONT AYARLARI ----------
TITLE_FONT = ("Arial", 20, "bold")
TEXT_FONT = ("Arial", 14)
BUTTON_FONT = ("Arial", 13, "bold")

IMAGE_SIZE = 200  # resim boyutu

# ---------- API FONKSİYONU ----------
def get_pokemon_info(pokemon_id):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()
    types = [t["type"]["name"] for t in data["types"]]

    return {
        "name": data["name"].capitalize(),
        "height": data["height"],
        "weight": data["weight"],
        "types": ", ".join(types),
        "image_url": data["sprites"]["front_default"]
    }

# ---------- RESİM YÜKLEME ----------
def load_image_from_url(url):
    response = requests.get(url)
    image = Image.open(BytesIO(response.content))
    image = image.resize((IMAGE_SIZE, IMAGE_SIZE), Image.LANCZOS)
    return ImageTk.PhotoImage(image)

# ---------- BUTON AKSİYONU ----------
def on_button_click():
    pokemon_id = entry.get()

    if not pokemon_id.isdigit():
        result_label.config(text="Lütfen sayısal bir Pokémon ID gir.")
        image_label.config(image="")
        return

    info = get_pokemon_info(pokemon_id)

    if info is None:
        result_label.config(text="Pokémon bulunamadı ❌")
        image_label.config(image="")
    else:
        result_label.config(
            text=(
                f"Ad: {info['name']}\n"
                f"Boy: {info['height']}\n"
                f"Kilo: {info['weight']}\n"
                f"Türler: {info['types']}"
            )
        )

        if info["image_url"]:
            photo = load_image_from_url(info["image_url"])
            image_label.config(image=photo)
            image_label.image = photo  # ⚠️ önemli

# ---------- TKINTER ARAYÜZ ----------
root = tk.Tk()
root.title("Pokémon ID Bilgi Uygulaması")
root.geometry("420x550")

title_label = tk.Label(
    root,
    text="Pokémon Bilgi Uygulaması",
    font=TITLE_FONT
)
title_label.pack(pady=10)

label = tk.Label(
    root,
    text="Pokémon ID gir:",
    font=TEXT_FONT
)
label.pack(pady=5)

entry = tk.Entry(
    root,
    font=TEXT_FONT,
    justify="center"
)
entry.pack(pady=5)

button = tk.Button(
    root,
    text="Bilgileri Getir",
    font=BUTTON_FONT,
    command=on_button_click
)
button.pack(pady=15)

image_label = tk.Label(root)
image_label.pack(pady=10)

result_label = tk.Label(
    root,
    text="",
    font=TEXT_FONT,
    justify="left"
)
result_label.pack(pady=10)

root.mainloop()
