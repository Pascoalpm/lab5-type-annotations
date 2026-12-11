# Без аннотаций
def total_price_no_annotations(price, tax):
    return price + price * tax

# С аннотациями
def total_price(price: float, tax: float) -> float:
    return price + price * tax

# mypy обнаружит ошибку, если передать строку:
# total_price("100", 0.2)