import sys


def parse_log_line(line: str) -> dict:
    date, time, level, message = line.split(" ", 3)
    return {"date": date, "time": time, "level": level, "message": message}


def load_logs(file_path: str) -> list:
    with open(file_path, "r", encoding="utf-8") as file:
        return [parse_log_line(line.strip()) for line in file if line.strip()]


def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    counts = {}
    for log in logs:
        counts[log["level"]] = counts.get(log["level"], 0) + 1
    return counts


def display_log_counts(counts: dict) -> None:
    print(f"{'Рівень логування':<17}| Кількість")
    print(f"{'-' * 17}|{'-' * 10}")
    for level, count in counts.items():
        print(f"{level:<17}| {count}")


def main():
    if len(sys.argv) < 2:
        print("Використання: python main.py <шлях_до_лог_файлу> [рівень_логування]")
        return

    try:
        logs = load_logs(sys.argv[1])
    except FileNotFoundError:
        print(f"Файл не знайдено: {sys.argv[1]}")
        return
    except (OSError, UnicodeDecodeError):
        print(f"Помилка читання файлу: {sys.argv[1]}")
        return
    except ValueError:
        print("Файл містить рядки некоректного формату")
        return

    display_log_counts(count_logs_by_level(logs))

    if len(sys.argv) > 2:
        level = sys.argv[2].upper()
        print(f"\nДеталі логів для рівня '{level}':")
        for log in filter_logs_by_level(logs, level):
            print(f"{log['date']} {log['time']} {log['level']} {log['message']}")


if __name__ == "__main__":
    main()
