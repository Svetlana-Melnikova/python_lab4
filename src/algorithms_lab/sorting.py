"""Сортировки для алгоритмического мини-пакета."""


def insertion_sort(items: list, key=None) -> list:
    """Отсортировать список вставками по возрастанию.

    Args:
        items: Список элементов.
        key: Функция для вычисления ключа сравнения. Если key равен
            None, сравниваются сами элементы.

    Returns:
        Новый отсортированный список. Исходный список не меняется.
        Элементы с равными ключами сохраняют исходный порядок.

    Raises:
        TypeError: Если items не список, заданный key нельзя вызвать
            или значения нельзя сравнить.
    """
    if not isinstance(items, list):
        raise TypeError("items должен быть списком.")
    if key is not None and not callable(key):
        raise TypeError("key должен быть функцией.")

    result = items.copy()

    for index in range(1, len(result)):
        item = result[index]
        item_key = item if key is None else key(item)
        position = index

        while position > 0:
            previous = result[position - 1]
            previous_key = previous if key is None else key(previous)

            if item_key < previous_key:
                result[position] = previous
                position -= 1
            else:
                break

        result[position] = item

    return result

def merge_sort(items: list, key=None) -> list:
    """Отсортировать список слиянием по возрастанию.

    Args:
        items: Список элементов.
        key: Функция для вычисления ключа сравнения. Если key равен
            None, сравниваются сами элементы.

    Returns:
        Новый отсортированный список. Исходный список не меняется.
        Элементы с равными ключами сохраняют исходный порядок.

    Raises:
        TypeError: Если items не список, заданный key нельзя вызвать
            или значения нельзя сравнить.
    """
    if not isinstance(items, list):
        raise TypeError("items должен быть списком.")
    if key is not None and not callable(key):
        raise TypeError("key должен быть функцией.")

    pairs = []
    for item in items:
        item_key = item if key is None else key(item)
        pairs.append((item_key, item))

    result = []
    for item_key, item in _merge_sort_pairs(pairs):
        result.append(item)

    return result


def _merge_sort_pairs(pairs: list) -> list:
    """Разделить пары пополам и слить отсортированные части.

    Args:
        pairs: Список пар (ключ сравнения, исходный элемент).

    Returns:
        Список пар в порядке возрастания ключей.

    Raises:
        TypeError: Если ключи нельзя сравнить.
    """
    if len(pairs) <= 1:
        return pairs

    middle = len(pairs) // 2
    left = _merge_sort_pairs(pairs[:middle])
    right = _merge_sort_pairs(pairs[middle:])

    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if right[j][0] < left[i][0]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged