import pyautogui
import time
import threading
import tkinter as tk
from tkinter import ttk

rodando = False
thread = None

# 🔥 CONFIGS
CONFIGS = {
    1: [(960, 540)],
    2: [(500, 500), (1400, 500)],
    3: [(300, 500), (960, 500), (1600, 500)],
    4: [(500, 400), (1400, 400), (500, 900), (1400, 900)]
}

def automacao(coords):
    global rodando
    time.sleep(2)

    while rodando:
        # 🔥 CLICA EM TODAS AS TELAS PRIMEIRO
        for (x, y) in coords:
            if not rodando:
                break

            pyautogui.click(x, y)
            time.sleep(0.3)
            pyautogui.press('down')

        # 🔥 DEPOIS ESPERA
        time.sleep(10)

def iniciar():
    global rodando, thread

    if rodando:
        return

    qtd = int(combo.get())
    coords = CONFIGS[qtd]

    rodando = True
    status_label.config(text="Status: Rodando", fg="green")

    thread = threading.Thread(target=automacao, args=(coords,))
    thread.start()

def parar():
    global rodando
    rodando = False
    status_label.config(text="Status: Parado", fg="red")

# 🎨 INTERFACE
root = tk.Tk()
root.title("Auto Reels Bot")
root.geometry("300x200")

tk.Label(root, text="Quantidade de telas:").pack(pady=10)

combo = ttk.Combobox(root, values=[1, 2, 3, 4], state="readonly")
combo.set(1)
combo.pack()

tk.Button(root, text="Iniciar", command=iniciar, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Parar", command=parar, bg="red", fg="white").pack()

status_label = tk.Label(root, text="Status: Parado", fg="red")
status_label.pack(pady=10)

root.mainloop()