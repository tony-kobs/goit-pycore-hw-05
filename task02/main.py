import re
from typing import Callable


def generate_numbers(text: str):
    # Окремі дійсні числа з дробовою частиною, не злиті з текстом
    pattern = r"(?<![\w.])\d+\.\d+(?![\w])(?!\.\d)"
    for match in re.finditer(pattern, text):
        yield float(match.group())


def sum_profit(text: str, func: Callable) -> float:
    return sum(func(text))


if __name__ == "__main__":
    text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."

    total_income = sum_profit(text, generate_numbers)
    print(f"Загальна сума: {total_income}")
