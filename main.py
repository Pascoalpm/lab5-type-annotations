from src.zadanie1 import add_check
from src.zadanie2 import universal_first


def main() -> None:
    print("Задание 1")
    add_check.safe_add(5, 10)
    add_check.safe_add("5", 10)

    print("\nЗадание 2")
    print(universal_first.get_first([10, 20, 30]))


if __name__ == "__main__":
    main()
