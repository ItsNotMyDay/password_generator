import tkinter as tk
from tkinter import messagebox
import string
import random

def generate_password():
    try:
        length = int(entry_length.get())
        if length <= 0:
            raise ValueError
        
        chars = ""
        # Проверяем каждый флаг отдельно
        if var_lower.get(): chars += string.ascii_lowercase   # abc...
        if var_upper.get(): chars += string.ascii_uppercase   # ABC...
        if var_digits.get(): chars += string.digits           # 0-9
        if var_symbols.get(): chars += string.punctuation      # !@#...
        
        if not chars:
            messagebox.showwarning("Ошибка", "Выберите хотя бы один параметр!")
            return
        
        password = "".join(random.choice(chars) for _ in range(length))
        entry_result.delete(0, tk.END)
        entry_result.insert(0, password)
    except ValueError:
        messagebox.showerror("Ошибка", "Введите целое число для длины")

root = tk.Tk()
root.title("Генератор паролей")
root.geometry("300x400")

tk.Label(root, text="Длина пароля:").pack(pady=5)
entry_length = tk.Entry(root)
entry_length.insert(0, "12")
entry_length.pack()

# Флаги для состава пароля
var_lower = tk.BooleanVar(value=True)
tk.Checkbutton(root, text="Строчные буквы (abc)", variable=var_lower).pack(anchor="w", padx=50)

var_upper = tk.BooleanVar(value=True)
tk.Checkbutton(root, text="Заглавные буквы (ABC)", variable=var_upper).pack(anchor="w", padx=50)

var_digits = tk.BooleanVar(value=True)
tk.Checkbutton(root, text="Цифры (0-9)", variable=var_digits).pack(anchor="w", padx=50)

var_symbols = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="Спецсимволы (!@#$)", variable=var_symbols).pack(anchor="w", padx=50)

tk.Button(root, text="Сгенерировать", command=generate_password, bg="#2196F3", fg="white").pack(pady=15)

entry_result = tk.Entry(root, font=("Courier", 12), justify="center")
entry_result.pack(pady=5, fill="x", padx=20)

root.mainloop()
