from typing import List, Optional, Union


def normalize(value: Union[int, float, str]) -> float:
    if isinstance(value, str):
        value = value.replace(",", ".")
        return float(value)
    return float(value)


def find_user_id(name: str) -> Optional[int]:
    users = {"Alice": 1, "Bob": 2}
    return users.get(name)


def process_grades(grades: List[float]) -> float:
    if not grades:
        return 0.0
    return sum(grades) / len(grades)
