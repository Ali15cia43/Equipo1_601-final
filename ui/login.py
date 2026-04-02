import tkinter as tk
from tkinter import messagebox
import json
from ui.menu import run_menu

USERS_FILE = "data/users.json"

def run_login():
    def login():
        name = entry_name.get()
        with open(USERS_FILE, "r") as f:
            users = json.load(f)
            user = next((u for u in users if u["name"] == name and u["active"]), None)
            if user:
                root.destroy()
                run_menu(user)
            else:
                messagebox.showerror("Error", "Usuario no encontrado o inactivo.")

    # Interfaz gráfica para el inicio de sesión
    root = tk.Tk()
    root.title("Inicio de Sesión")

    tk.Label(root, text="Nombre de usuario:").pack(pady=10)
    entry_name = tk.Entry(root)
    entry_name.pack(pady=10)

    tk.Button(root, text="Iniciar Sesión", command=login).pack(pady=20)

    root.mainloop()
