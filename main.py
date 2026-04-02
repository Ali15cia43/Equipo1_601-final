import os
import json
from ui import setup
from ui import login

# Ruta del archivo de usuarios
USERS_FILE = "data/users.json"

def main():
    # Verificar si existe al menos un administrador
    if not os.path.exists(USERS_FILE) or not has_admin():
        setup.run_initial_setup()
    else:
        login.run_login()

def has_admin():
    """Verifica si existe al menos un administrador en el sistema."""
    with open(USERS_FILE, "r") as f:
        users = json.load(f)
        return any(user["role"] == "admin" for user in users)

if __name__ == "__main__":
    main()