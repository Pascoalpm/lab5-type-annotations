from typing import TypeVar, List, Sequence

# Создаём обобщённый тип T
T = TypeVar("T")

def get_first(items: Sequence[T]) -> T:
    """Возвращает первый элемент коллекции любого типа."""
    if not items:
        raise ValueError("Коллекция пуста")
    return items[0]

if __name__ == "__main__":
    # Тест 1: список целых чисел
    numbers: List[int] = [10, 20, 30]
    result1 = get_first(numbers)
    print(f"Первый элемент списка чисел: {result1} (тип: {type(result1).__name__})")

    # Тест 2: список строк
    words: List[str] = ["Python", "Java", "C++"]
    result2 = get_first(words)
    print(f"Первый элемент списка строк: {result2} (тип: {type(result2).__name__})")

    # Тест 3: кортеж (tuple)
    scores = (4.5, 3.2, 5.0)
    result3 = get_first(scores)
    print(f"Первый элемент кортежа: {result3} (тип: {type(result3).__name__})")