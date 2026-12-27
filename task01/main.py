def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0
        if n == 1:
            return 1
        # Повертаємо вже обчислене значення з кешу
        if n in cache:
            return cache[n]

        # Обчислюємо рекурсивно та зберігаємо результат у кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


if __name__ == "__main__":
    fib = caching_fibonacci()

    print(fib(10))  # 55
    print(fib(15))  # 610
