from src.orders import calculate_total


def test_rounding_behavior():
    items = [{"price": 10.333, "quantity": 1}]
    result = calculate_total(items)
    assert result == 10.33
