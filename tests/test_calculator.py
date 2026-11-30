import pytest
from calculator import add, subtract, multiply, divide


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_subtract_numbers():
    assert subtract(10, 4) == 6


def test_multiply_by_zero():
    assert multiply(7, 0) == 0


def test_divide_numbers():
    assert divide(12, 3) == 4


def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError, match="division by zero"):
        divide(5, 0)
