from typing import Any


def add(a: int, b: int) -> int:
    return a + b


def safe_add(a: Any, b: Any) -> None:
    if isinstance(a, int) and isinstance(b, int):
        print("Типы верны")
        result = add(a, b)
        print(f"Результат: {result}")
    else:
        print(
            f"Ошибка типов! Первый аргумент: {type(a).__name__}, второй: {type(b).__name__}"
        )


if __name__ == "__main__":
    safe_add(5, 10)
    safe_add(5, "10")
