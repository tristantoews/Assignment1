# 1. Creating the function
def get_string_information(strings):
    result = {}

    # 2. Creating a for loop to calculate the strings length
    for word in strings:
        length = len(word)

         # 3. determine if the length of the string is even or odd
        even_or_odd = 'even' if length % 2 == 0 else 'odd'

         # 4. Assign information to the string using 'word'
        result[word] = {
            'length': length,
            'even_or_odd': even_or_odd
         }

    # 5. return information
    return result

input_list = ["data", "science"]
output = get_string_information(input_list)
print(output)
