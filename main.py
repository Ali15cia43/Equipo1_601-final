import sys
import os

# Agregar la raíz del proyecto al PATH
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from db.database import initialize_database, get_admin_user
from ui.login_window import show_create_admin_window, show_login_window

def main():
    initialize_database()
    admin = get_admin_user()
    if admin:
        show_login_window()
    else:
        show_create_admin_window()

if __name__ == "__main__":
    main()