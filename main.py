from src.zadanie1 import add_check
from src.zadanie2 import typing_examples


def main() -> None:
    print("Задание 1")
    add_check.safe_add(5, 10)
    add_check.safe_add("5", 10)

    print("\nЗадание 2")
    print(typing_examples.normalize("3,14"))
    print(typing_examples.find_user_id("Alice"))


if __name__ == "__main__":
    main()
