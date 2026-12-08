"""Поиск k-го наименьшего элемента алгоритмом Quickselect."""

from random import choice


def quickselect(items: list, k: int):
    """Найти k-й наименьший элемент списка.

    Args:
        items: Список сравнимых между собой элементов.
        k: Номер элемента в порядке возрастания. Нумерация с 1.

    Returns:
        Элемент с номером k. Повторяющиеся элементы учитываются
        отдельно. Исходный список не меняется.

    Raises:
        TypeError: Если items не список, k не целое число
            или элементы нельзя сравнить.
        ValueError: Если k выходит за пределы от 1 до длины списка.
    """
    if not isinstance(items, list):
        raise TypeError("items должен быть списком.")
    if type(k) is not int:
        raise TypeError("k должно быть целым числом.")
    if k < 1 or k > len(items):
        raise ValueError("k должно быть от 1 до длины списка.")

    remaining = items

    while True:
        pivot = choice(remaining)
        smaller = []
        larger = []
        equal_count = 0

        for item in remaining:
            if item < pivot:
                smaller.append(item)
            elif pivot < item:
                larger.append(item)
            else:
                equal_count += 1

        if k <= len(smaller):
            remaining = smaller
        elif k <= len(smaller) + equal_count:
            return pivot
        else:
            k -= len(smaller) + equal_count
            remaining = larger