def get_negative_numbers(numbers):
    result = []
    for number in numbers:
        if number < 0:
            result.append(number)
    return result

print(get_negative_numbers([-3, 5, -7, 0, 2]))  