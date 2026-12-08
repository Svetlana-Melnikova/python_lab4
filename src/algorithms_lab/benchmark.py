"""Замер времени сортировок и запись результатов в CSV."""

import csv
from statistics import median
from time import perf_counter

from .generators import generate_data
from .sorting import insertion_sort, merge_sort


def run_benchmark(output_path: str = "benchmark_results.csv") -> None:
    """Сравнить две сортировки и сохранить результаты замеров.

    Args:
        output_path: Путь к CSV-файлу с результатами.

    Raises:
        OSError: Если файл с результатами не удаётся записать.
    """
    sizes = [100, 1000, 10000]
    kinds = ["random", "sorted", "reverse", "nearly_sorted", "duplicates"]
    algorithms = [insertion_sort, merge_sort]
    repeats = 5

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["dataset", "algorithm", "size", "repeats", "median_ms", "growth_vs_previous_size", "expected_complexity"])

        for kind in kinds:
            previous_times = {}
            for size in sizes:
                values = generate_data(size, kind, seed=42)

                for sort in algorithms:
                    times = []
                    for _ in range(repeats):
                        data = values.copy()
                        started = perf_counter()
                        sort(data)
                        times.append((perf_counter() - started) * 1000)

                    median_ms = median(times)
                    previous_ms = previous_times.get(sort)
                    growth = ""
                    if previous_ms is not None and previous_ms > 0:
                        growth = f"{median_ms / previous_ms:.2f}"
                    previous_times[sort] = median_ms

                    if sort is merge_sort:
                        complexity = "O(n log n)"
                    elif kind == "sorted" or kind == "nearly_sorted":
                        complexity = "O(n)"
                    else:
                        complexity = "O(n^2) worst case"

                    writer.writerow([
                        kind, sort.__name__, size, repeats,
                        f"{median_ms:.6f}", growth, complexity,
                    ])


if __name__ == "__main__":
    run_benchmark()
    print("Результаты записаны в benchmark_results.csv")