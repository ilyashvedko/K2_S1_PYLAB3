import random
import time


def sort_task():
    numbers = []
    for i in range(300000):
        numbers.append(random.randint(1, 1000000))
    numbers.sort()


def measure_once():
    start = time.perf_counter()  
    sort_task()
    end = time.perf_counter()  
    return end - start  


def format_time(seconds):
    minutes = int(seconds // 60)  
    rest = seconds - minutes * 60  
    return f"{minutes:02d}:{rest:06.3f}"




def ask_runs():
    while True:
        try:
            runs = int(input("Сколько раз запустить функцию? "))
            if runs <= 0:
                print("Число должно быть больше нуля.")
            else:
                return runs
        except ValueError:
            print("Нужно ввести целое число.")

def main():
    while True:
        runs = ask_runs()
        times = [] 

        for number in range(1, runs + 1):
            seconds = measure_once()
            times.append(seconds)
            print(f"Запуск {number}: {format_time(seconds)}")
        average = sum(times) / len(times)
        print(f"\nСреднее время: {format_time(average)}")
        print(f"Самый быстрый: {format_time(min(times))}")
        print(f"Самый медленный: {format_time(max(times))}")
        answer = input("\nЗапустить ещё раз? (да/нет): ").strip().lower()
        if answer not in ("да", "д", "yes", "y"):
            break


if __name__ == "__main__":
    main()

