"""Модуль поразрядной сортировки целых чисел."""


def radix_sort(items: list) -> list:
    """Отсортировать целые числа поразрядной сортировкой.

    Args:
        items: Список целых чисел. Допускаются отрицательные значения.

    Returns:
        Новый список чисел по возрастанию. Исходный список не меняется.

    Raises:
        TypeError: Если items не список или в нём есть нецелые элементы.
    """
    if not isinstance(items, list):
        raise TypeError("items должен быть списком.")
    for number in items:
        if type(number) is not int:
            raise TypeError("В списке должны быть только целые числа.")

    result = items.copy()
    if not result:
        return result

    minimum = min(result)
    distance = max(result) - minimum
    place = 1

    while place <= distance:
        buckets = [[] for _ in range(10)]

        for number in result:
            digit = ((number - minimum) // place) % 10
            buckets[digit].append(number)

        result = []
        for bucket in buckets:
            result.extend(bucket)

        place *= 10

    return result