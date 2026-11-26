# UMBRELLA CORPORATION
import tkinter as tk
from PIL import Image, ImageTk

# Personalizar janela
window = tk.Tk()
window.title("Umbrella Corps - Access")
window.geometry("800x500")
window.configure(bg = "#000000")

title = tk.Label(
  window, text = "Umbrella Corporation",
  font = "Arial 24 bold",
  fg = "#FFFFFF",
  bg = "#343232"
)
title.pack(pady = (55, 10))

board_user = tk.Frame(
    window, bg = "#343232",
    padx = 10,
    pady = 5
)
board_user.pack(pady = 10)

user = tk.Label(
  board_user, text = "Usuário:",
  font = "Arial 14",
  fg = "#FFFFFF",
  bg = "#343232"
)
user.pack(pady = 5)

campo_user = tk.Entry(
  board_user, font = ("Arial, 12"),
  width = 30
)
campo_user.pack()

board_password = tk.Frame(
    window, bg = "#343232",
    padx = 10,
    pady = 5
)
board_password.pack(pady = 10)

password = tk.Label(
    board_password, text = "Senha:",
    font = ("Arial", 10, "bold"),
    fg = "#FFFFFF",
    bg = "#343232"
)
password.pack(pady = (15, 5))

campo_password = tk.Entry(
    board_password, font = ("Arial", 12),
    width = 30,
    show = "*"
)
campo_password.pack()

button = tk.Button(
    window, text = "Entrar",
    font = ("Arial", 12, "bold"),
    fg = "#FFFFFF",
    bg = "#343232",
    width = 20
)
button.pack(pady = 30)

warning = tk.Label(
  window, text = "Unauthorized access is strictly prohibited.",
  font = "Arial 10 italic",
  fg = "#FFFFFF",
  bg = "#343232"
)
warning.pack(pady = 5)
window.mainloop()
