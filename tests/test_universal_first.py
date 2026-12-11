from src.zadanie2.universal_first import get_first

def test_get_first_int() -> None:
    assert get_first([10, 20, 30]) == 10

def test_get_first_str() -> None:
    assert get_first(["Python", "Java"]) == "Python"
