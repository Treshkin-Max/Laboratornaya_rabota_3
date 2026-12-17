ЛАБОРАТОРНАЯ РАБОТА № 3 — ОБРАБОТКА МАССИВОВ

Запуск из папки проекта:
  python mathtool.py fill -c 5 --seed 42
  python mathtool.py sort -m bubble -i example.txt
  python mathtool.py sort -m counting -i example.txt --order desc
  python mathtool.py search -v 43 -i example_sorted.txt

Если команда python не работает в Windows, попробуйте:
  py mathtool.py ...

Файлы:
  mathtool.py — обработчики команд;
  cli.py — параметры командной строки;
  calc/arrays.py — генерация, чтение, запись и двоичный поиск;
  calc/sorting.py — четыре сортировки;
  tests.txt — примеры тестов и результаты замеров;
  benchmark.py — повторный запуск замеров.

ВАЖНО:
Методички требует сохранить команды предыдущих лабораторных работ.
В этом комплекте реализованы команды fill, sort и search из лабораторной № 3.
Если в вашем старом mathtool.py были команды предыдущих работ, перенесите их
обработчики и параметры в этот проект, не удаляя старый функционал.
