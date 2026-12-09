from src.orders import calculate_total

def test_calculate_total_float_precision():
    items = [
        {
            "price": 0.1,
            "quantity": 3
        }
    ]
    result = calculate_total(items)
    assert result == 0.3
