"""Модуль внешней сортировки целых чисел из файла."""

from collections import deque
from heapq import merge
from pathlib import Path
from tempfile import TemporaryDirectory

from .sorting import merge_sort


def external_sort(input_path, output_path, chunk_size: int = 1000) -> None:
    """Отсортировать числа из файла и записать результат в выходной файл.

    Args:
        input_path: Путь к файлу с одним целым числом на строку.
        output_path: Путь к файлу результата. Его папка должна существовать.
        chunk_size: Максимальное количество чисел в одной порции.

    Raises:
        TypeError: Если размер порции не целое число.
        ValueError: Если размер порции меньше 1 или во входе есть строка
            без целого числа.
        OSError: Если при работе с файлами возникла ошибка.
    """
    if type(chunk_size) is not int:
        raise TypeError("Размер порции должен быть целым числом.")
    if chunk_size < 1:
        raise ValueError("Размер порции должен быть положительным.")

    destination = Path(output_path)

    with TemporaryDirectory(dir=destination.parent) as temp_dir:
        folder = Path(temp_dir)
        files = deque()
        chunk = []

        with open(input_path, encoding="utf-8") as source:
            for line in source:
                chunk.append(int(line))

                if len(chunk) == chunk_size:
                    path = folder / f"part_{len(files)}.txt"
                    _write_chunk(chunk, path)
                    files.append(path)
                    chunk = []

        if chunk or not files:
            path = folder / f"part_{len(files)}.txt"
            _write_chunk(chunk, path)
            files.append(path)

        merge_number = 0

        while len(files) > 1:
            left_path = files.popleft()
            right_path = files.popleft()
            path = folder / f"merged_{merge_number}.txt"

            _merge_files(left_path, right_path, path)
            left_path.unlink()
            right_path.unlink()

            files.append(path)
            merge_number += 1

        files[0].replace(destination)


def _write_chunk(chunk: list, path: Path) -> None:
    """Записать одну отсортированную порцию во временный файл.

    Args:
        chunk: Список целых чисел.
        path: Путь к временному файлу.

    Raises:
        OSError: Если файл не удаётся записать.
    """
    with path.open("w", encoding="utf-8") as file:
        for number in merge_sort(chunk):
            print(number, file=file)


def _merge_files(left_path: Path, right_path: Path, output_path: Path) -> None:
    """Объединить два отсортированных файла.

    Args:
        left_path: Путь к первому файлу.
        right_path: Путь ко второму файлу.
        output_path: Путь к файлу результата.

    Raises:
        OSError: Если не удаётся прочитать или записать файл.
    """
    with left_path.open(encoding="utf-8") as left:
        with right_path.open(encoding="utf-8") as right:
            with output_path.open("w", encoding="utf-8") as output:
                for number in merge(map(int, left), map(int, right)):
                    print(number, file=output)