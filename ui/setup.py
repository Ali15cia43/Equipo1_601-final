import tkinter as tk
from tkinter import messagebox
from crypto.keys import generate_keys
import json
import os

USERS_FILE = "data/users.json"

def run_initial_setup():
    def create_admin():
        name = entry_name.get()
        if name.strip() == "":
            messagebox.showerror("Error", "El nombre no puede estar vacío.")
            return
        
        # Generar claves para el administrador
        private_key, public_key = generate_keys(name)
        
        # Crear archivo de usuarios si no existe
        if not os.path.exists(USERS_FILE):
            with open(USERS_FILE, "w") as f:
                json.dump([], f)
        
        # Guardar usuario administrador
        with open(USERS_FILE, "r+") as f:
            users = json.load(f)
            users.append({
                "name": name,
                "role": "admin",
                "private_key": private_key,
                "public_key": public_key,
                "active": True
            })
            f.seek(0)
            json.dump(users, f, indent=4)
        
        messagebox.showinfo("Éxito", "Administrador creado correctamente.")
        root.destroy()

    # Interfaz gráfica para la configuración inicial
    root = tk.Tk()
    root.title("Configuración Inicial")

    tk.Label(root, text="Nombre del administrador:").pack(pady=10)
    entry_name = tk.Entry(root)
    entry_name.pack(pady=10)

    tk.Button(root, text="Crear Administrador", command=create_admin).pack(pady=20)

    root.mainloop()
