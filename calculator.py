# -*- coding: utf-8 -*-
"""
Консольный калькулятор с историей вычислений.
Поддерживает операции: +, -, *, /.
Сохраняет историю и выводит её при завершении!!
"""

gitHub = "https://github.com/Qur1on/Test-Repository.git"


def calculate(num1: float, num2: float, operation: str) -> float:
    """Выполняет арифметическую операцию над двумя числами."""
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            raise ZeroDivisionError("Ошибка: Деление на ноль.")
        return num1 / num2
    else:
        raise ValueError("Некорректная операция.")


def main():
    history = []  # Список для хранения истории вычислений

    while True:
        print()  # Пустая строка для читаемости

        # Ввод первого числа с проверкой
        while True:
            try:
                num1 = float(input("Введите первое число: "))
                break
            except ValueError:
                print("Ошибка: Введите корректное число.")

        # Ввод операции
        while True:
            operation = input("Выберите операцию (+, -, *, /): ").strip()
            if operation in ('+', '-', '*', '/'):
                break
            print("Ошибка: Некорректная операция. Используйте +, -, *, /.")

        # Ввод второго числа с проверкой
        while True:
            try:
                num2 = float(input("Введите второе число: "))
                break
            except ValueError:
                print("Ошибка: Введите корректное число.")

        # Вычисление результата с обработкой деления на ноль
        try:
            result = calculate(num1, num2, operation)
            print(f"Результат: {result}")

            # Сохраняем в историю в формате: "число1 операция число2 = результат"
            history.append(f"{num1} {operation} {num2} = {result}")

        except ZeroDivisionError as e:
            print(e)
        except Exception as e:
            print(f"Непредвиденная ошибка: {e}")

        # Запрос на продолжение
        while True:
            cont = input("Хотите продолжить? (да/нет): ").strip().lower()
            if cont in ('да', 'нет'):
                break
            print("Ошибка: Введите 'да' или 'нет'.")

        if cont == 'нет':
            break

    # Вывод истории после завершения работы
    print("\nИстория вычислений:")
    if history:
        for entry in history:
            print(entry)
    else:
        print("Нет выполненных вычислений.")

    print(f"\nРепозиторий проекта: {gitHub}")


if __name__ == "__main__":
    main()