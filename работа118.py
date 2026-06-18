import os
import tkinter as tk
from tkinter import messagebox, ttk

# Визначаємо шлях до файлу в паці зі скриптом
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "textbooks.txt")


def додатися_підручник():
    предмет = combo_subject.get()
    рік_текст = entry_year.get()

    if not предмет:
        messagebox.showerror("Помилка", "Будь ласка, оберіть предмет зі списку!")
        return

    if not рік_текст.isdigit():
        messagebox.showerror(
            "Помилка", "Рік видання повинен бути числовим значенням!"
        )
        return

    try:
        with open(FILE_PATH, "a", encoding="utf-8") as file:
            file.write(f"{предмет};{рік_текст}\n")
    except PermissionError:
        messagebox.showerror(
            "Помилка доступу",
            "Не вдалося записати файл! Перевірте, чи не відкритий він в іншій програмі.",
        )
        return
    except Exception as e:
        messagebox.showerror("Помилка файлу", f"Не вдалося записати файл: {e}")
        return

    messagebox.showinfo("Успіх", "Дані про підручник успішно збережено!")
    entry_year.delete(0, tk.END)


def показати_статистику():
    лічильник_фізика = 0
    лічильник_хімія = 0

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line in lines:
            line = line.strip()
            if not line:
                continue

            предмет, рік_стр = line.split(";")
            рік = int(рік_стр)

            if рік > 1995:
                if предмет == "Фізика":
                    лічильник_фізика += 1
                elif предмет == "Хімія":
                    лічильник_хімія += 1

        повідомлення = (
            f"Кількість підручників, виданих пізніше 1995 року:\n\n"
            f"📚 Фізика: {лічильник_фізика} шт.\n"
            f"📚 Хімія: {лічильник_хімія} шт."
        )
        messagebox.showinfo("Результати аналізу", повідомлення)

    except FileNotFoundError:
        messagebox.showwarning(
            "Увага", "Файл із даними ще не створено. Спочатку додайте підручники!"
        )
    except PermissionError:
        messagebox.showerror(
            "Помилка доступу", "Закрийте файл 'textbooks.txt' в інших програмах."
        )
    except Exception as e:
        messagebox.showerror(
            "Помилка", f"Сталася помилка при читанні файлу: {e}"
        )


# Функція для закриття повноекранного режиму
def закрити_програму():
    root.destroy()


# Ініціалізація головного вікна
root = tk.Tk()
root.title("Сучасний облік підручників")

# Включаємо повноекранний режим
root.attributes("-fullscreen", True)
root.configure(bg="#F0F2F5")  # Сучасний світло-сірий фон сайту/додатку

# Налаштування стилів для Combobox (щоб збільшити його та змінити шрифт)
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TCombobox",
    fieldbackground="white",
    background="#E0E0E0",
    font=("Segoe UI", 16),
)
root.option_add("*TCombobox*Listbox.font", ("Segoe UI", 16))

# --- Кнопка виходу з програми (вгорі праворуч) ---
btn_exit = tk.Button(
    root,
    text="❌ Закрити програму",
    command=закрити_програму,
    font=("Segoe UI", 12, "bold"),
    bg="#E53935",
    fg="white",
    bd=0,
    cursor="hand2",
    activebackground="#D32F2F",
    activeforeground="white",
)
btn_exit.place(relx=0.99, rely=0.01, anchor="ne")

# --- Головний контейнер (картка по центру екрана) ---
card = tk.Frame(root, bg="white", bd=1, relief="solid", highlightthickness=0)
# Колір рамки робимо ледь помітним (імітація тіні)
card.configure(highlightbackground="#E0E0E0", highlightcolor="#E0E0E0")
card.place(relx=0.5, rely=0.5, anchor="center", width=550, height=520)

# Заголовок всередині картки
lbl_title = tk.Label(
    card,
    text="Облік шкільних підручників",
    font=("Segoe UI", 22, "bold"),
    bg="white",
    fg="#1A237E",
)
lbl_title.pack(pady=(30, 20))

# 1. Елементи для вибору предмета
lbl_subject = tk.Label(
    card, text="Оберіть шкільний предмет:", font=("Segoe UI", 14), bg="white"
)
lbl_subject.pack(anchor="w", padx=50, pady=(10, 2))

combo_subject = ttk.Combobox(
    card, values=["Фізика", "Хімія"], state="readonly", justify="center"
)
combo_subject.pack(fill="x", padx=50, ipady=4)

# 2. Елементи для введення року
lbl_year = tk.Label(
    card, text="Введіть рік видання:", font=("Segoe UI", 14), bg="white"
)
lbl_year.pack(anchor="w", padx=50, pady=(15, 2))

entry_year = tk.Entry(
    card,
    font=("Segoe UI", 16),
    justify="center",
    bd=1,
    relief="solid",
    bg="#FAFAFA",
)
entry_year.pack(fill="x", padx=50, ipady=6)

# 3. Кнопка збереження (Зелена)
btn_add = tk.Button(
    card,
    text="💾 Зберегти підручник у файл",
    command=додатися_підручник,
    font=("Segoe UI", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    bd=0,
    cursor="hand2",
    activebackground="#43A047",
    activeforeground="white",
)
btn_add.pack(fill="x", padx=50, pady=(35, 10), ipady=8)

# 4. Кнопка статистики (Синя)
btn_stats = tk.Button(
    card,
    text="📊 Показати статистику (>1995)",
    command=показати_статистику,
    font=("Segoe UI", 14, "bold"),
    bg="#2196F3",
    fg="white",
    bd=0,
    cursor="hand2",
    activebackground="#1E88E5",
    activeforeground="white",
)
btn_stats.pack(fill="x", padx=50, pady=5, ipady=8)


# Ефекти підсвічування кнопок при наведенні мишки (Hover effect)
def on_enter_add(e):
    btn_add["bg"] = "#43A047"


def on_leave_add(e):
    btn_add["bg"] = "#4CAF50"


def on_enter_stats(e):
    btn_stats["bg"] = "#1E88E5"


def on_leave_stats(e):
    btn_stats["bg"] = "#2196F3"


def on_enter_exit(e):
    btn_exit["bg"] = "#C62828"


def on_leave_exit(e):
    btn_exit["bg"] = "#E53935"


btn_add.bind("<Enter>", on_enter_add)
btn_add.bind("<Leave>", on_leave_add)
btn_stats.bind("<Enter>", on_enter_stats)
btn_stats.bind("<Leave>", on_leave_stats)
btn_exit.bind("<Enter>", on_enter_exit)
btn_exit.bind("<Leave>", on_leave_exit)

# Запуск програми
root.mainloop()