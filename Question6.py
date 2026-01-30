# 1. define a function that takes a list of numbers
from unittest import result


def distribution_analysis(numbers):

    # 2. sort and count the list
    sorted_numbers = sorted(numbers)
    total_count = len(numbers)

    # 3. get unique values in ascending order
    unique_values = sorted(set(numbers))
    result = {}

    # 4. count how many elements are <= the current unique value
    for val in unique_values:
        count_le = len([x for x in numbers if x <= val])

    # 5. calculate percentage
        percentage = (count_le / total_count) * 100
        result[val] = percentage

    return result

# 6. print the function analysis
numbers = [3, 1, 2, 3, 4, 2]
print(distribution_analysis(numbers))



