"""Стек для алгоритмического мини-пакета."""


class Stack:
    """Хранить элементы в порядке «последним пришёл — первым вышел»."""

    def __init__(self) -> None:
        """Создать пустой стек."""
        self._items = []

    def push(self, item) -> None:
        """Добавить элемент на вершину стека.

        Args:
            item: Элемент для добавления.
        """
        self._items.append(item)

    def pop(self):
        """Извлечь верхний элемент стека.

        Returns:
            Элемент, который был на вершине.

        Raises:
            IndexError: Если стек пуст.
        """
        if len(self._items) == 0:
            raise IndexError("Стек пуст.")
        return self._items.pop()

    def peek(self):
        """Посмотреть верхний элемент стека.

        Returns:
            Верхний элемент. Он остаётся в стеке.

        Raises:
            IndexError: Если стек пуст.
        """
        if len(self._items) == 0:
            raise IndexError("Стек пуст.")
        return self._items[-1]

    def __len__(self) -> int:
        """Вернуть количество элементов в стеке."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Вернуть True, если в стеке есть хотя бы один элемент."""
        return len(self._items) > 0