# 1. define a function to calaulate exponent
def power_function(x, y):
    return x ** y

# 2. get the input list
pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]

# 3. initialize list
results = []

# 4. create for loop
for x, y in pairs:
    #5. make sure pairs values are not negative
    if y >= 0:
        # 6. call function and store the result
        pair_reselt = power_function(x, y)
        results.append(pair_reselt)

# 7. print the result
print(results)