"""Настройка параметров командной строки."""
import argparse
from calc.arrays import MIN_VALUE, MAX_VALUE, MAX_COUNT, MAX_SEARCH
from calc.sorting import METHODS


def build_parser():
    parser = argparse.ArgumentParser(description="Обработка массивов целых чисел")
    commands = parser.add_subparsers(dest="command", required=True)

    fill = commands.add_parser("fill", help="создать случайный массив")
    fill.add_argument("-c", "--count", type=int, required=True)
    fill.add_argument("--min", dest="min_value", type=int, default=MIN_VALUE)
    fill.add_argument("--max", dest="max_value", type=int, default=MAX_VALUE)
    fill.add_argument("--seed", type=int)
    fill.add_argument("-o", "--output")
    fill.set_defaults(handler=handle_fill_placeholder)

    sort = commands.add_parser("sort", help="отсортировать массив")
    sort.add_argument("-m", "--method", choices=list(METHODS), required=True)
    sort.add_argument("--order", choices=("asc", "desc"), default="asc")
    sort.add_argument("-i", "--input")
    sort.add_argument("-o", "--output")
    sort.set_defaults(handler=handle_sort_placeholder)

    search = commands.add_parser("search", help="найти число двоичным поиском")
    search.add_argument("-v", "--value", type=int, required=True)
    search.add_argument("-i", "--input")
    search.set_defaults(handler=handle_search_placeholder)
    return parser


# Эти функции заменяются обработчиками из mathtool.py после создания парсера.
def handle_fill_placeholder(args):
    raise RuntimeError("Обработчик fill не подключён")

def handle_sort_placeholder(args):
    raise RuntimeError("Обработчик sort не подключён")

def handle_search_placeholder(args):
    raise RuntimeError("Обработчик search не подключён")
