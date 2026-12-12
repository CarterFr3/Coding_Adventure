# Learn how to use a function you define in a for loop to count how many even numbers are in a list


numbers = [3, 8, 5, 12, 7, 6]


# Step 1: Finish this function so it returns True if n is even, and False if it is odd
# Hint: a number is even if n % 2 == 0

def is_even(n: int) -> bool:
    ### Your code here
    print(f"Inside is_even {n}")
    if n % 2 == 0:
        return True



    ### End of your code
    return False


assert is_even(4) == True, f"Expected is_even(4) to be True, but got {is_even(4)}"
assert is_even(7) == False, f"Expected is_even(7) to be False, but got {is_even(7)}"
print("is_even function passed all tests!")

# Step 2: Count how many numbers in the list are even
# Use your is_even function inside a for loop

def count_evens(numbers: list[int]) -> int:
    count = 0

    ### Your code here
    for num in numbers:
        if is_even(num):
            count += 1



    ### End of your code

    return count


assert is_even(4) == True, f"Expected is_even(4) to be True, but got {is_even(4)}"
assert is_even(7) == False, f"Expected is_even(7) to be False, but got {is_even(7)}"

expected_count = 3  # 8, 12, and 6
count = count_evens(numbers)
assert count == expected_count, f"Expected {expected_count}, but got {count}"

print("All tests passed!")
