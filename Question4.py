from random import random

values = [random() for i in range(20)]
x = random()

# 1. sort the list
values.sort()

# 2. find all the indices where the list value is greater than or equal to x with a for loop
indices_matching = []
for i in range(len(values)):
    if values[i] >= x:
        indices_matching.append(i)

# 3. print the sorted list, print the x value, print the first matching index with logic
print(f"Sorted list: {values}")
print(f"Value of x: {x}")

if len(indices_matching) > 0:
    print(f'First matching index: {indices_matching[0]}')
else:
    print('No matching index')
