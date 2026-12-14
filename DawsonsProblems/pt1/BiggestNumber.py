
numbers = [4, 17, 9, 2, 23, 11]


def find_biggest(numbers: list[int]) -> int:
    biggest = numbers[0]

    # Look through the list and find the biggest number
    # Try not to use max() - use a for loop, an if statement, and a variable

    ### Your code here
    for largest in numbers:
        if largest > biggest:
            biggest = largest



    ### End of your code

    return biggest


expected_biggest = 23
biggest = find_biggest(numbers)

assert biggest == expected_biggest, f"Expected {expected_biggest}, but got {biggest}"

print("All tests passed!")
