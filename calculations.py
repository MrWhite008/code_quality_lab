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


def analize(a):
    if len(a) == 0:
        return None
    s = 0
    mx = a[0]
    mn = a[0]
    for x in a:
        s += x
        if x > mx:
            mx = x
        if x < mn:
            mn = x
    return mn, mx, s / len(a)
