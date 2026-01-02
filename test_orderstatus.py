import pytest
from order_status import get_order_status

def test_order_processing():
    assert get_order_status(0) == "Order Processing"
    assert get_order_status(2) == "Order Processing"

def test_shipped():
    assert get_order_status(3) == "Shipped"
    assert get_order_status(5) == "Shipped"

def test_delivered():
    assert get_order_status(6) == "Delivered"
    assert get_order_status(10) == "Delivered"

def test_invalid_days():
    assert get_order_status(-1) == "Invalid number of days"
