# Learn how to use a for loop to build a new list


numbers = [1, 5, 10]


def double_numbers(numbers: list[int]) -> list[int]:
    doubled = []

    # Multiply each number by 2 and add it to the doubled list
    # Hint: doubled.append(6) puts a 6 at the end of the list

    ### Your code here
    for num in numbers:
        double = 2 # Making a variable of the doubled value
        output = num * double # Making an output variable 
        doubled.append(output) # Append to the empty list


    ### End of your code

    return doubled


expected_doubled = [2, 10, 20]
doubled = double_numbers(numbers)

assert doubled == expected_doubled, f"Expected {expected_doubled}, but got {doubled}"

print("All tests passed!")
