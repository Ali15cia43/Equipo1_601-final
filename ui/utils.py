from tkinter import filedialog

def open_file(title="Seleccionar archivo"):
    file_path = filedialog.askopenfilename(title=title)
    return file_path
