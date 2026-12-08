"""Тесты алгоритмов, стека, генераторов и отчёта benchmark."""

import csv
from collections import Counter

import pytest
from hypothesis import given
from hypothesis import strategies as st

from algorithms_lab.benchmark import run_benchmark
from algorithms_lab.euclid import euclid_iterative, euclid_recursive
from algorithms_lab.external_sort import external_sort
from algorithms_lab.generators import generate_data
from algorithms_lab.radix import radix_sort
from algorithms_lab.selection import quickselect
from algorithms_lab.sorting import insertion_sort, merge_sort
from algorithms_lab.stack import Stack


def test_euclid():
    """Проверить НОД для обычных чисел, отрицательных чисел и нулей."""
    cases = [(48, 18, 6), (18, 48, 6), (-48, 18, 6), (0, 7, 7), (7, 0, 7), (0, 0, 0)]

    for a, b, expected in cases:
        assert euclid_iterative(a, b) == expected
        assert euclid_recursive(a, b) == expected


def test_euclid_invalid_input():
    """Проверить ошибки при аргументах неподходящего типа."""
    for euclid in (euclid_iterative, euclid_recursive):
        with pytest.raises(TypeError):
            euclid(4.5, 2)
        with pytest.raises(TypeError):
            euclid(4, "2")


def test_sort():
    """Проверить обе сортировки и сохранение исходного списка."""
    cases = [([], []), ([5], [5]), ([1, 2, 3], [1, 2, 3]), ([3, 2, 1], [1, 2, 3]), ([3, -1, 3, 0], [-1, 0, 3, 3])]

    for sort in (insertion_sort, merge_sort):
        for items, expected in cases:
            original = items.copy()
            result = sort(items)

            assert result == expected
            assert result is not items
            assert items == original


def test_sort_stability():
    """Проверить порядок разных элементов с одинаковым ключом."""
    words = ["кот", "а", "дом", "б"]

    for sort in (insertion_sort, merge_sort):
        assert sort(words, key=len) == ["а", "б", "кот", "дом"]


def test_sort_invalid_input():
    """Проверить ошибки при неверном входе и неверном ключе."""
    for sort in (insertion_sort, merge_sort):
        with pytest.raises(TypeError):
            sort((3, 1))
        with pytest.raises(TypeError):
            sort([3, 1], key=5)
        with pytest.raises(TypeError):
            sort([3, "а"])


def test_stack():
    """Проверить добавление, просмотр, извлечение и размер стека."""
    stack = Stack()
    assert len(stack) == 0
    assert not stack

    stack.push(10)
    stack.push(20)

    assert len(stack) == 2
    assert stack
    assert stack.peek() == 20
    assert len(stack) == 2
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0
    assert not stack


def test_empty_stack():
    """Проверить ошибки при извлечении и просмотре пустого стека."""
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


def test_generators():
    """Проверить пять видов наборов и воспроизводимость по seed."""
    kinds = ["random", "sorted", "reverse", "nearly_sorted", "duplicates"]

    for kind in kinds:
        first = generate_data(100, kind, seed=42)
        second = generate_data(100, kind, seed=42)

        assert len(first) == 100
        assert first == second
        assert generate_data(0, kind, seed=42) == []

    ordered = list(range(100))
    assert generate_data(100, "sorted") == ordered
    assert generate_data(100, "reverse") == ordered[::-1]

    nearly_sorted = generate_data(100, "nearly_sorted", seed=42)
    assert sorted(nearly_sorted) == ordered

    different_positions = 0
    for i in range(len(ordered)):
        if nearly_sorted[i] != ordered[i]:
            different_positions += 1

    assert 0 < different_positions < len(ordered) // 2

    duplicates = generate_data(100, "duplicates", seed=42)
    assert len(set(duplicates)) <= 5


def test_quickselect():
    """Проверить выбор каждой позиции, в том числе при повторах."""
    items = [7, -2, 4, 4, 9]
    expected = [-2, 4, 4, 7, 9]

    for k in range(1, len(items) + 1):
        assert quickselect(items, k) == expected[k - 1]

    assert items == [7, -2, 4, 4, 9]


def test_quickselect_invalid_k():
    """Проверить ошибки для пустого списка и неверных позиций."""
    with pytest.raises(ValueError):
        quickselect([], 1)
    with pytest.raises(ValueError):
        quickselect([4], 0)
    with pytest.raises(ValueError):
        quickselect([4], 2)
    with pytest.raises(TypeError):
        quickselect([4], 1.5)


def test_external_sort(tmp_path):
    """Проверить сортировку файла, разделённого на четыре порции."""
    source = tmp_path / "input.txt"
    output = tmp_path / "output.txt"
    source.write_text("7\n-2\n4\n4\n9\n0\n-7\n", encoding="utf-8")

    external_sort(source, output, chunk_size=2)

    assert output.read_text(encoding="utf-8") == "-7\n-2\n0\n4\n4\n7\n9\n"


def test_external_sort_empty_file(tmp_path):
    """Проверить, что сортировка пустого файла даёт пустой результат."""
    source = tmp_path / "input.txt"
    output = tmp_path / "output.txt"
    source.write_text("", encoding="utf-8")

    external_sort(source, output, chunk_size=2)

    assert output.read_text(encoding="utf-8") == ""


def test_external_sort_invalid_input(tmp_path):
    """Проверить, что ошибка во входе сохраняет существующий результат."""
    source = tmp_path / "input.txt"
    output = tmp_path / "output.txt"
    source.write_text("7\n-2\nошибка\n", encoding="utf-8")
    output.write_text("10\n", encoding="utf-8")

    with pytest.raises(ValueError):
        external_sort(source, output, chunk_size=2)

    assert output.read_text(encoding="utf-8") == "10\n"


def test_radix_examples():
    """Проверить граничные примеры и ошибку неверного типа."""
    assert radix_sort([]) == []
    assert radix_sort([5, 5, 5]) == [5, 5, 5]
    assert radix_sort([17, -20, 0, -3, 17]) == [-20, -3, 0, 17, 17]

    with pytest.raises(TypeError):
        radix_sort([1, 2.5])


@given(st.lists(st.integers()))
def test_radix_properties(items):
    """Проверить порядок, сохранение элементов и исходного списка."""
    original = items.copy()
    result = radix_sort(items)

    assert result == sorted(result)
    assert Counter(result) == Counter(original)
    assert items == original
    assert result is not items


def test_benchmark_report(tmp_path):
    """Проверить, что CSV содержит все комбинации и пять повторов."""
    output = tmp_path / "benchmark_results.csv"
    run_benchmark(str(output))

    with output.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    combinations = set()
    for row in rows:
        combinations.add((row["dataset"], row["algorithm"], row["size"]))

        assert int(row["repeats"]) == 5
        assert float(row["median_ms"]) >= 0
        assert row["expected_complexity"]

        if row["size"] != "100":
            assert float(row["growth_vs_previous_size"]) > 0

    assert len(rows) == 30

    kinds = ["random", "sorted", "reverse", "nearly_sorted", "duplicates"]
    for kind in kinds:
        for algorithm in ("insertion_sort", "merge_sort"):
            for size in ("100", "1000", "10000"):
                assert (kind, algorithm, size) in combinations