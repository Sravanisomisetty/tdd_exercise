import pytest
from process_order import process_order
 
def test_valid_order_returns_dict():
    result = process_order(42, 7, 5, 'paypal')
    assert isinstance(result, dict)
 
def test_valid_order_status_is_confirmed():
    result = process_order(42, 7, 5, 'paypal')
    assert result['status'] == 'confirmed'
 
def test_valid_order_contains_correct_customer_id():
    result = process_order(42, 7, 5, 'paypal')
    assert result['customer_id'] == 42
 
def test_valid_order_contains_correct_quantity():
    result = process_order(42, 7, 5, 'paypal')
    assert result['quantity'] == 5
 
def test_valid_order_has_positive_order_id():
    result = process_order(42, 7, 5, 'paypal')
    assert 'order_id' in result
    assert isinstance(result['order_id'], int)
    assert result['order_id'] > 0
 
def test_quantity_zero_raises_value_error():
    with pytest.raises(ValueError):
        process_order(1, 1, 0, 'credit_card')
 
def test_quantity_negative_raises_value_error():
    with pytest.raises(ValueError):
        process_order(1, 1, -1, 'credit_card')
 
def test_quantity_over_100_raises_value_error():
    with pytest.raises(ValueError):
        process_order(1, 1, 101, 'credit_card')
 
def test_invalid_payment_method_raises_value_error():
    with pytest.raises(ValueError):
        process_order(1, 1, 5, 'bitcoin')
 
def test_payment_method_is_case_sensitive():
    with pytest.raises(ValueError):
        process_order(1, 1, 5, 'Credit_Card')