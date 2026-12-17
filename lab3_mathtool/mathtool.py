"""Консольное приложение для обработки массивов."""
import sys
import time
from cli import build_parser
from calc.arrays import (
    MIN_VALUE, MAX_VALUE, MAX_COUNT, MAX_SEARCH,
    fill_array, read_array, write_array, binary_search
)
from calc.sorting import METHODS


def measure(name, operation, parameters):
    """Измеряет только время выполнения вычислительной операции."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def save_or_print(values, output):
    """Выводит массив или записывает его в файл."""
    if output:
        write_array(values, output)
        print(f"Записано элементов: {len(values)} в файл {output}")
    else:
        print(" ".join(str(x) for x in values))


def handle_fill(args):
    if not 1 <= args.count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not MIN_VALUE <= args.min_value <= MAX_VALUE:
        raise ValueError(f"минимум должен быть в диапазоне {MIN_VALUE}..{MAX_VALUE}")
    if not MIN_VALUE <= args.max_value <= MAX_VALUE:
        raise ValueError(f"максимум должен быть в диапазоне {MIN_VALUE}..{MAX_VALUE}")
    if args.min_value > args.max_value:
        raise ValueError("минимум не должен быть больше максимума")
    values = measure("fill", fill_array,
                     (args.count, args.min_value, args.max_value, args.seed))
    save_or_print(values, args.output)
    return 0


def handle_sort(args):
    values = read_array(args.input)
    descending = args.order == "desc"
    method = METHODS[args.method]
    measure(f"sort ({args.method})", method, (values, descending))
    save_or_print(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    if abs(args.value) > MAX_SEARCH:
        raise ValueError(f"модуль искомого числа не должен быть больше {MAX_SEARCH}")
    values = read_array(args.input)
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")
    index = measure("search", binary_search, (values, args.value))
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def main():
    parser = build_parser()
    # Подключаем обработчики команд к параметрам argparse.
    from cli import handle_fill_placeholder, handle_sort_placeholder, handle_search_placeholder
    args = parser.parse_args()
    try:
        handlers = {"fill": handle_fill, "sort": handle_sort, "search": handle_search}
        return handlers[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
