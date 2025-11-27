import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Ustawienia Systemu")
root.geometry("400x350")

def save_settings():
    pbar.start(10)

    root.after(3000, finish_saving)

def finish_saving():
    pbar.stop()

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both", pady=10, padx=10)

tab_appearance = ttk.Frame(notebook, padding=10)
tab_privacy = ttk.Frame(notebook, padding=10)

notebook.add(tab_appearance, text="Wygląd")
notebook.add(tab_privacy, text="Prywatność")

ttk.Label(tab_appearance, text="Wybierz motyw:").pack(anchor="w", pady=5)

theme_options = ["Jasny", "Ciemny", "Systemowy"]
theme_combo = ttk.Combobox(tab_appearance, values=theme_options, state="readonly")
theme_combo.current(0)
theme_combo.pack(fill="x", pady=5)

contrast_var = tk.BooleanVar()
contrast_check = ttk.Checkbutton(tab_appearance, text="Włącz wysoki kontrast", variable=contrast_var)
contrast_check.pack(anchor="w", pady=10)

ttk.Label(tab_privacy, text="Poziom udostępniania danych:").pack(anchor="w", pady=5)

privacy_var = tk.StringVar(value="Anonimowe")

options = {
    "Wszystkie": "all",
    "Anonimowe": "anon",
    "Żadne": "none",
}

for text, value in options.items():
    ttk.Radiobutton(tab_privacy, text=text, variable=privacy_var, value=value)\
        .pack(anchor="w", pady=3)

pbar = ttk.Progressbar(root, mode="indeterminate", length=300)
pbar.pack(pady=10)

save_button = ttk.Button(root, text="Zapisz Ustawienia", command=save_settings)
save_button.pack()

root.mainloop()
