import tkinter as tk
from tkinter import ttk

data = [
    ("Продукты", 100),
    ("Одежда", 200),
    ("Продукты", 300),
    ("Одежда", 150)
]

result = {}

for category, amount in data:
    result[category] = result.get(category, 0) + amount

print(result)

window = tk.Tk()
window.title("Проверка лабораторной №12")
window.geometry("450x230")

label = tk.Label(
    window,
    text="Проверяем лабораторную...",
    font=("Arial", 16)
)
label.pack(pady=25)

progress = ttk.Progressbar(
    window, length=350, maximum=100
)
progress.pack(pady=15)


def checking(percent=0):
    progress["value"] = percent

    if percent < 100:
        window.after(50, checking, percent + 1)
    else:
        label.config(
            text="Работа идеальна! Оценка: 5",
            fg="green"
        )


checking()
window.mainloop()

# Писал всё самостоятельно без ChatGPT Plus с 33 процентами недельного лимита, который обновиться через 3 d 22 h,
# А так, написал сам, только приколюха нейронная)) в обоих заданиях