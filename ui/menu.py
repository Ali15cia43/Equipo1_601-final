import tkinter as tk
from tkinter import messagebox
from ui.utils import open_file
from crypto.sign import sign_document
from crypto.verify import verify_signature

def run_menu(user):
    def sign():
        file_path = open_file()
        if file_path:
            success = sign_document(file_path, user["private_key"])
            if success:
                messagebox.showinfo("Éxito", "Documento firmado correctamente.")
            else:
                messagebox.showerror("Error", "Error al firmar el documento.")

    def verify():
        file_path = open_file()
        sig_path = open_file(title="Seleccionar firma")
        if file_path and sig_path:
            valid = verify_signature(file_path, sig_path, user["public_key"])
            if valid:
                messagebox.showinfo("Éxito", "La firma es válida.")
            else:
                messagebox.showerror("Error", "La firma no es válida.")

    def logout():
        root.destroy()
        from ui.login import run_login
        run_login()

    # Interfaz gráfica para el menú principal
    root = tk.Tk()
    root.title(f"Menú Principal - {user['name']} ({user['role']})")

    tk.Button(root, text="Firmar Documento", command=sign).pack(pady=10)
    tk.Button(root, text="Verificar Firma", command=verify).pack(pady=10)
    tk.Button(root, text="Cerrar Sesión", command=logout).pack(pady=10)

    root.mainloop()
