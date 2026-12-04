import pytest

from calculations import (
    analize_measurements,
    calculate_average,
    count_positive,
    find_max,
)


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
    assert find_max([5, 10, 20]) == 20


def test_negative_find_max():
    assert find_max([-10, 0, 20]) == 20


def test_count_positive():
    assert count_positive([20, -10, 1]) == 2


def test_zero_count_positive():
    assert count_positive([10, 0, -30]) == 1


def test_analize_measurements():
    assert analize_measurements([30, 10, 30]) == (10, 30, 70 / 3)


def test_zero_analize_measurements():
    assert analize_measurements([30, 0, 60]) == (0, 60, 30)


def test_single_analize_measurements():
    assert analize_measurements([4]) == (4, 4, 4)


def test_negative_analize_measurements():
    assert analize_measurements([-10, 30, -5]) == (-10, 30, 5)


def test_analyze_empty():
    with pytest.raises(ValueError):
        analize_measurements([])
