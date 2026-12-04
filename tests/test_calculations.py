import pytest

from calculations import calculate_average, count_positive, find_max


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_average_positive():
    assert calculate_average([10, 20, 30]) == 20


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_negative():
    assert calculate_average([-10, 0, 10]) == 0


def test_find_max():
    assert find_max([5, 10, 20])


def test_negative_find_max():
    assert find_max([-10, 0, 20])


def test_count_positive():
    assert count_positive([20, -10, 1])


def test_zero_count_positive():
    assert count_positive([10, 0, -30])
