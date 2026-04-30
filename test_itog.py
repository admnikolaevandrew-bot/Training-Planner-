#1. Импортируем необходимые библиотеки
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from datetime import datetime

#2. Создаём основное окно и поля формы
root = tk.Tk()
root.title("Training Planner")

# Дата
tk.Label(root, text="Дата (ДД.ММ.ГГГГ):").grid(row=0, column=0, padx=5, pady=5)
date_var = tk.StringVar()
date_entry = tk.Entry(root, textvariable=date_var)
date_entry.grid(row=0, column=1, padx=5, pady=5)

# Тип тренировки
tk.Label(root, text="Тип тренировки:").grid(row=1, column=0, padx=5, pady=5)
type_var = tk.StringVar()
type_entry = tk.Entry(root, textvariable=type_var)
type_entry.grid(row=1, column=1, padx=5, pady=5)

# Длительность
tk.Label(root, text="Длительность (мин):").grid(row=2, column=0, padx=5, pady=5)
duration_var = tk.StringVar()
duration_entry = tk.Entry(root, textvariable=duration_var)
duration_entry.grid(row=2, column=1, padx=5, pady=5)

#3. Кнопка «Добавить тренировку»

def add_training():
    date_str = date_var.get()
    training_type = type_var.get()
    duration_str = duration_var.get()

    # Проверка корректности данных
    try:
        # Проверка формата даты
        datetime.strptime(date_str, "%d.%m.%Y")
    except ValueError:
        messagebox.showerror("Ошибка", "Некорректный формат даты! Используйте ДД.ММ.ГГГГ")
        return

    # Проверка длительности
    if not duration_str.isdigit() or int(duration_str) <= 0:
        messagebox.showerror("Ошибка", "Длительность должна быть положительным числом!")
        return

    # Добавляем запись в таблицу
    tree.insert('', 'end', values=(date_str, training_type, duration_str))

    # Очистка полей
    date_var.set('')
    type_var.set('')
    duration_var.set('')

tk.Button(root, text="Добавить тренировку", command=add_training).grid(row=3, column=0, columnspan=2, pady=10)

#4. Таблица для отображения данных

columns = ("Дата", "Тип тренировки", "Длительность")
tree = ttk.Treeview(root, columns=columns, show='headings')
for col in columns:
    tree.heading(col, text=col)
tree.grid(row=4, column=0, columnspan=4, padx=5, pady=5)

#5. Фильтрация


# Фильтр по типу
tk.Label(root, text="Фильтр по типу:").grid(row=5, column=0, padx=5, pady=5, sticky='e')
filter_type_var = tk.StringVar()
filter_type_entry = tk.Entry(root, textvariable=filter_type_var)
filter_type_entry.grid(row=5, column=1, padx=5, pady=5)

# Фильтр по дате
tk.Label(root, text="Фильтр по дате (ДД.ММ.ГГГГ):").grid(row=6, column=0, padx=5, pady=5, sticky='e')
filter_date_var = tk.StringVar()
filter_date_entry = tk.Entry(root, textvariable=filter_date_var)
filter_date_entry.grid(row=6, column=1, padx=5, pady=5)

def apply_filters():
    type_filter = filter_type_var.get().lower()
    date_filter = filter_date_var.get()

    # Удаляем все текущие записи
    for item in tree.get_children():
        tree.delete(item)

    # Восстанавливаем данные из файла или из сохранённых данных
    for entry in data:
        match_type = (type_filter in entry["Тип тренировки"].lower()) if type_filter else True
        match_date = (entry["Дата"] == date_filter) if date_filter else True
        if match_type and match_date:
            tree.insert('', 'end', values=(entry["Дата"], entry["Тип тренировки"], entry["Длительность"]))

tk.Button(root, text="Применить фильтр", command=apply_filters).grid(row=6, column=2, padx=5, pady=5)

#6. Сохранение и загрузка данных через JSON

data = []

def save_to_json():
    global data
    # собираем все данные из таблицы
    data = []
    for item in tree.get_children():
        values = tree.item(item)['values']
        data.append({
            "Дата": values[0],
            "Тип тренировки": values[1],
            "Длительность": values[2]
        })

    filename = filedialog.asksaveasfilename(defaultextension=".json")
    if filename:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

def load_from_json():
    global data
    filename = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
    if filename:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        # очищаем таблицу
        for item in tree.get_children():
            tree.delete(item)
        # добавляем данные
        for entry in data:
            tree.insert('', 'end', values=(entry["Дата"], entry["Тип тренировки"], entry["Длительность"]))

# Добавляем кнопки для сохранения/загрузки
tk.Button(root, text="Сохранить", command=save_to_json).grid(row=7, column=0, padx=5, pady=5)
tk.Button(root, text="Загрузить", command=load_from_json).grid(row=7, column=1, padx=5, pady=5)


root.mainloop()