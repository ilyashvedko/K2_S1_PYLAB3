import csv
import os
from datetime import datetime, date, timedelta

FILENAME = "work_log.csv"
HEADER = ["Сотрудник", "Начало", "Конец"]
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
DATE_FORMAT = "%Y-%m-%d"

def read_log():
    records = []

    if not os.path.exists(FILENAME):
        return records

    try:
        with open(FILENAME, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file, delimiter=";")
            for row in reader:
                records.append({
                    "name": row["Сотрудник"],
                    "start": row["Начало"],
                    "end": row["Конец"],
                })
    except (OSError, KeyError) as error:
        print(f"Ошибка чтения файла: {error}")

    return records


def write_log(records):
    try:
        with open(FILENAME, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(HEADER)
            for record in records:
                writer.writerow([record["name"], record["start"], record["end"]])
    except OSError as error:
        print(f"Ошибка записи файла: {error}")

def find_open_record(records, name):
    for record in records:
        if record["name"].lower() == name.lower() and record["end"] == "":
            return record
    return None 

def start_day(records):
    name = input("Имя сотрудника: ").strip()
    if name == "":
        print("Ошибка. имя не может быть пустым.")
        return

    if find_open_record(records, name) is not None:
        print("Ошибка. рабочий день уже начат, сначала отметьте конец.")
        return

    now = datetime.now().strftime(TIME_FORMAT)
    records.append({"name": name, "start": now, "end": ""})
    write_log(records)
    print(f"Начало рабочего дня зарегистрировано: {now}")


def end_day(records):
    name = input("Имя сотрудника: ").strip()

    record = find_open_record(records, name)
    if record is None:
        print("Ошибка. у этого сотрудника нет начатого рабочего дня.")
        return

    now = datetime.now().strftime(TIME_FORMAT)
    record["end"] = now
    write_log(records)
    print(f"Конец рабочего дня зарегистрирован: {now}")


def format_duration(duration):
    total_minutes = int(duration.total_seconds() // 60)
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours} ч {minutes:02d} мин"


def show_stats(records, name, date_from, date_to):
    total = timedelta(0) 
    work_days = set()

    for record in records:
        if record["name"].lower() != name.lower() or record["end"] == "":
            continue

        try:
            start = datetime.strptime(record["start"], TIME_FORMAT)
            end = datetime.strptime(record["end"], TIME_FORMAT)
        except ValueError:
            continue

        total += end - start
        work_days.add(start.date())

    print(f"\nСтатистика: {name}, с {date_from} по {date_to}")
    if len(work_days) == 0:
        print("За этот период данных нет.")
        return

    average = total / len(work_days)
    print(f"Отработано дней: {len(work_days)}")
    print(f"Общее время работы: {format_duration(total)}")
    print(f"Среднее время в день: {format_duration(average)}")


def week_stats(records):
    name = input("Имя сотрудника: ").strip()
    date_to = date.today()
    date_from = date_to - timedelta(days=6)
    show_stats(records, name, date_from, date_to)


def ask_date(question):
    while True:
        text = input(question).strip()
        try:
            return datetime.strptime(text, DATE_FORMAT).date()
        except ValueError:
            print("Ошибка: формат даты.")


def period_stats(records):
    name = input("Имя сотрудника: ").strip()
    date_from = ask_date("Начало периода (ГГГГ-ММ-ДД): ")
    date_to = ask_date("Конец периода (ГГГГ-ММ-ДД): ")

    show_stats(records, name, date_from, date_to)

def main():
    records = read_log()

    while True:
        print("\n ||| МЕНЮ ||| ")
        print("1. Начать рабочий день")
        print("2. Закончить рабочий день")
        print("3. Статистика за неделю")
        print("4. Статистика за период")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            start_day(records)
        elif choice == "2":
            end_day(records)
        elif choice == "3":
            week_stats(records)
        elif choice == "4":
            period_stats(records)
        elif choice == "0":
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()

