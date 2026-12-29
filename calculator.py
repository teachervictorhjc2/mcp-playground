"""簡易計算機模組。"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def calculate(expression):
    return eval(expression)


if __name__ == "__main__":
    print(add(1, 2))
    print(divide(10, 2))
    print(average([1, 2, 3]))
    print(calculate("3 * (4 + 5)"))
