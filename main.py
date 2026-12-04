from calculations import (
    analize_measurements,
    calculate_average,
    count_positive,
    find_max,
)

average = calculate_average([10, 20, 30])
maximum = find_max([-10, -5, -20])
poistive_nbmbers = count_positive([-1, 0, 1])
analize = analize_measurements([20, 30, 10])

assert calculate_average([10, 20, 30]) == 20, "Среднее значение расчитано неверно"
assert find_max([-10, -5, -20]) == -5
assert count_positive([-1, 0, 1]) == 1


print("Все проверки пройдены")
