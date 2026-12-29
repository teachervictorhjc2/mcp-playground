"""簡易計算機模組。"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    """回傳 a 除以 b 的結果；b 為 0 時拋出 ValueError。"""
    if b == 0:
        raise ValueError("除數不可為 0")
    return a / b


def average(numbers):
    """回傳平均值；numbers 為空時拋出 ValueError。"""
    if len(numbers) == 0:
        raise ValueError("無法計算空列表的平均值")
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
