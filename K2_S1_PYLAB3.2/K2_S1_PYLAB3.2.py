from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def ask_datetime():
    while True:
        text = input("Введите дату и время (ГГГГ-ММ-ДД ЧЧ:ММ:СС): ").strip()
        try:
            return datetime.strptime(text, DATETIME_FORMAT)
        except ValueError:
            print("Ошибка. неверный формат")


def ask_zone(question):
    while True:
        name = input(question).strip()
        try:
            return ZoneInfo(name)
        except (ZoneInfoNotFoundError, ValueError):
            print("Ошибка. такой часовой пояс не найден")


def convert_time(naive_time, from_zone, to_zone):
 
    time_in_source = naive_time.replace(tzinfo=from_zone)
    time_in_target = time_in_source.astimezone(to_zone)
    return time_in_target


def main():
    print("Примеры поясов: Europe/Minsk, Europe/Moscow, Europe/London,")
    print("America/New_York, Asia/Tokyo, UTC\n")

    while True:
        naive_time = ask_datetime()
        from_zone = ask_zone("Из какого часового пояса: ")
        to_zone = ask_zone("В какой часовой пояс: ")

        result = convert_time(naive_time, from_zone, to_zone)
        print(f"\nРезультат: {result.strftime(DATETIME_FORMAT)}")

        answer = input("\nКонвертировать ещё? (да/нет): ").strip().lower()
        if answer not in ("да", "д", "yes", "y"):
            break


if __name__ == "__main__":
    main()
