"""Четыре алгоритма сортировки массива."""
from calc.arrays import MIN_VALUE, MAX_VALUE


def out_of_order(a, b, descending):
    """Проверяет, нужно ли поменять соседние/сравниваемые элементы."""
    if descending:
        return a < b
    return a > b


def bubble(values, descending=False):
    """Сортировка пузырьком."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Сортировка выбором."""
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортировка вставками."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Сортировка подсчётом для значений от MIN_VALUE до MAX_VALUE."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1
    numbers = range(len(counts) - 1, -1, -1) if descending else range(len(counts))
    k = 0
    for number in numbers:
        for _ in range(counts[number]):
            values[k] = number + MIN_VALUE
            k += 1


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
