def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список пуст")
    total = 0
    for number in numbers:
        total = total + number
    return total / (len(numbers))


def find_max(numbers):
    maxi = numbers[0]
    for number in numbers:
        maxi = max(maxi, number)
    return maxi


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count = count + 1
    return count


def analize_measurements(numbers):
    if not numbers:
        raise ValueError("Список пуст")
    total = 0
    maxi = numbers[0]
    mini = numbers[0]
    for number in numbers:
        total += number
        maxi = max(maxi, number)
        mini = min(mini, number)
    average = total / len(numbers)
    return mini, maxi, average
