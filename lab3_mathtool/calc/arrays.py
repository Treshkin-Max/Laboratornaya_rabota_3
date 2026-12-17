"""Генерация, чтение, запись и поиск в массивах."""
import random
import sys

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def fill_array(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт список случайных целых чисел."""
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def read_array(path=None):
    """Читает массив из UTF-8-файла или с клавиатуры."""
    if path:
        with open(path, "r", encoding="utf-8-sig") as file:
            content = file.read()
    else:
        print("Введите числа через пробел или запятую. Пустая строка завершает ввод:",
              file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        content = " ".join(lines)

    words = content.replace(",", " ").split()
    if not words:
        raise ValueError("массив пуст")
    try:
        values = [int(word) for word in words]
    except ValueError:
        raise ValueError("массив должен содержать только целые числа")
    if not 1 <= len(values) <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    return values


def write_array(values, path):
    """Записывает массив одной строкой в UTF-8."""
    with open(path, "w", encoding="utf-8") as file:
        file.write(" ".join(str(x) for x in values) + "\n")


def binary_search(values, target):
    """Возвращает индекс найденного числа или None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None
