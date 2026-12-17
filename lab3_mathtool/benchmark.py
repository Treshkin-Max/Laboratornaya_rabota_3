"""Выполняет по три замера четырёх сортировок для трёх размеров."""
import random
import statistics
import time
from calc.sorting import METHODS

def main():
    random.seed(1)
    for size in (1000, 3000, 10000):
        source = [random.randint(-100, 100) for _ in range(size)]
        print(f"\nРазмер массива: {size}")
        for name, method in METHODS.items():
            results = []
            for _ in range(3):
                values = source.copy()
                start = time.perf_counter()
                method(values, False)
                results.append(time.perf_counter() - start)
            print(f"{name:10} {results[0]:.6f}  {results[1]:.6f}  "
                  f"{results[2]:.6f}  среднее {statistics.mean(results):.6f} с")

if __name__ == "__main__":
    main()
