# 1. store a threshold value in a variable
threshold = 100
product = 1
CurrentNumber = 1

# 2. keep track of the current multiplier using a while loop
# the while loop continues until product is larger than the threshold
while product <= threshold:
    CurrentNumber += 1
    product *= CurrentNumber

# 3. printing out the final results
print(f'Final Product: {product}')
print(f'Integer that exceeded the threshold: {CurrentNumber}')







