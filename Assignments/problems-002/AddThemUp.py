# Learn how to use a for loop to go through a list one number at a time


numbers = [1, 2, 3, 4]


def add_them_up(numbers: list[int]) -> int:
    total = 0

    # Add every number in the list to total
    # Try not to use sum() - use a for loop
    # Hint: put print(total) inside your loop to watch it grow

    ### Your code here
    for row in numbers: # Loop through the numbers in the row
        total += row # 0 gets replaces in this case by 1, then when 2 comes through, 1 + 2 is added and the output from that is now the new total. 
        print(total) # Prints the sum of each number so it grows

    ### End of your code

    return total


expected_total = 10  # 1 + 2 + 3 + 4
total = add_them_up(numbers)

assert total == expected_total, f"Expected {expected_total}, but got {total}"

print("All tests passed!")
