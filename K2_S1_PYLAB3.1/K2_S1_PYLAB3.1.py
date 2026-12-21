import json
from datetime import datetime, date

FILENAME = "tasks.json"
DATETIME_FORMAT = "%Y-%m-%d %H:%M"

def get_time(task):
    return datetime.strptime(task["datetime"], DATETIME_FORMAT)

def load_tasks():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Ошибка: файл tasks.json повреждён. Начинаем с пустого списка.")
        return []
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return []

    if not isinstance(data, list):
        print("Ошибка: в файле ожидался список задач.")
        return []

    tasks = []
    for task in data:
        try:
            get_time(task) 
            tasks.append(task)
        except (KeyError, ValueError, TypeError):
            print(f"Пропущена некорректная запись: {task}")

    tasks.sort(key=get_time)
    return tasks


def save_tasks(tasks):
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)
    except OSError as error:
        print(f"Ошибка записи файла: {error}")

def print_tasks(tasks):
    if len(tasks) == 0:
        print("Задач нет.")
        return
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task['datetime']} - {task['title']}")

def add_task(tasks):
    print("\nДобавление задачи")
    title = input("Название задачи: ").strip()
    if title == "":
        print("Ошибка: название не может быть пустым.")
        return

    date_text = input("Дата (ГГГГ-ММ-ДД): ").strip()
    time_text = input("Время (ЧЧ:ММ): ").strip()
    try:
        when = datetime.strptime(date_text + " " + time_text, DATETIME_FORMAT)
    except ValueError:
        print("Ошибка: неверный формат даты или времени.")
        return

    task = {"title": title, "datetime": when.strftime(DATETIME_FORMAT)}
    tasks.append(task)
    tasks.sort(key=get_time)
    save_tasks(tasks)
    print("Задача добавлена.")

def show_today(tasks):
    print("\nЗадачи на сегодня:")
    today = date.today()

    today_tasks = []
    for task in tasks:
        if get_time(task).date() == today:
            today_tasks.append(task)

    print_tasks(today_tasks)


def delete_task(tasks):
    print("\nУдаление задачи")
    if len(tasks) == 0:
        print("Задач нет.")
        return

    print_tasks(tasks)
    try:
        number = int(input("Номер задачи для удаления: "))
    except ValueError:
        print("Ошибка: нужно ввести число.")
        return

    if number < 1 or number > len(tasks):
        print("Ошибка: задачи с таким номером нет.")
        return

    removed = tasks.pop(number - 1)
    save_tasks(tasks)
    print(f"Задача {removed['title']} удалена.")

def main():
    tasks = load_tasks()

    while True:
        print("\n ||| МЕНЮ ||| ")
        print("1. Добавить задачу")
        print("2. Показать все задачи")
        print("3. Показать задачи на сегодня")
        print("4. Удалить задачу")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            print("\nВсе задачи:")
            print_tasks(tasks)
        elif choice == "3":
            show_today(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "0":
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()

