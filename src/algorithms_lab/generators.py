"""Генерация наборов данных для сравнения сортировок."""

import random


def generate_data(size: int, kind: str, seed=None) -> list:
    """Создать список целых чисел заданного вида.

    Args:
        size: Количество элементов. Допускается ноль.
        kind: Вид набора — random, sorted, reverse, nearly_sorted или duplicates.
        seed: Целое число для повторения результата или None.

    Returns:
        Новый список из size целых чисел.

    Raises:
        TypeError: Если size, kind или seed имеют неподходящий тип.
        ValueError: Если размер отрицательный или вид набора неизвестен.
    """
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом.")
    if not isinstance(kind, str):
        raise TypeError("Вид набора должен быть строкой.")
    if seed is not None and type(seed) is not int:
        raise TypeError("seed должен быть целым числом или None.")
    if size < 0:
        raise ValueError("Размер не может быть отрицательным.")

    if kind == "sorted":
        return list(range(size))
    if kind == "reverse":
        return list(range(size - 1, -1, -1))

    rng = random.Random(seed)

    if kind == "random":
        return [rng.randint(-size, size) for _ in range(size)]
    if kind == "duplicates":
        return [rng.randint(0, 4) for _ in range(size)]
    if kind == "nearly_sorted":
        values = list(range(size))
        if size >= 2:
            swap_count = max(1, size // 20)
            positions = rng.sample(range(0, size - 1, 2), swap_count)
            for i in positions:
                values[i], values[i + 1] = values[i + 1], values[i]
        return values

    raise ValueError("Неизвестный вид набора.")