from src.zadanie2.typing_examples import find_user_id, normalize


def test_normalize() -> None:
    assert normalize("3,14") == 3.14


def test_find_user_id() -> None:
    assert find_user_id("Alice") == 1
    assert find_user_id("Charlie") is None
