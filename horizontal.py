import pyautogui
import time
import threading
import tkinter as tk

rodando = False
thread = None

# 🔥 SUA COORDENADA
x, y = 1308, 560

def automacao():
    global rodando
    time.sleep(2)

    while rodando:
        pyautogui.click(x, y)
        time.sleep(0.5)
        pyautogui.press('right')
        time.sleep(10)

def iniciar():
    global rodando, thread

    if rodando:
        return

    rodando = True
    status_label.config(text="Status: Rodando", fg="green")

    thread = threading.Thread(target=automacao)
    thread.start()

def parar():
    global rodando
    rodando = False
    status_label.config(text="Status: Parado", fg="red")

# 🎨 INTERFACE
root = tk.Tk()
root.title("Auto Reels Simples")
root.geometry("300x180")

tk.Label(root, text="Bot de passar Reels").pack(pady=10)

tk.Button(root, text="Iniciar", command=iniciar, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Parar", command=parar, bg="red", fg="white").pack()

status_label = tk.Label(root, text="Status: Parado", fg="red")
status_label.pack(pady=10)

root.mainloop()