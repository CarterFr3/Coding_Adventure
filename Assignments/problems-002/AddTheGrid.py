# Learn how to use a for loop inside another for loop


grid = [
    [1, 2, 3], # <-- to access row, use grid[0]. To access values in the list, use their index [0, 1, 2]
    [4, 5, 6], # <-- to access row, use grid[1]. To access values in the list, use their index [0, 1, 2]
]


def add_the_rows(grid: list[list[int]]) -> list[int]:
    row_totals = []

    # Add up each row on its own, and put each row's total in the row_totals list
    # The grid is a list of rows, and each row is a list of numbers
    # Use one for loop to go through the rows, and another inside it to go through the numbers
    # Try not to use sum()
    # Hint: each row needs its own total that starts at 0

    ### Your code here
    # To access the grid, use for loop to go through the grid. 
    # To access the items, use another for loop and call the grid
    
    for row in grid: # Run through the 2 rows within the grid
        total = 0 # Start from 0 and add each item in row as it looks through the row items
        for num in row: # Go through each number in the current row
            total += num # 0 gets replaces in this case by 1, then when 2 comes through, 1 + 2 is added and the output from that is now the new total. 
        row_totals.append(total) # When all the items in each of the rows gets added, it then loops through again and inputs the final total in each row into the empty list
    print(row_totals)
    


    ### End of your code

    return row_totals


expected_totals = [6, 15]  # 1 + 2 + 3 and 4 + 5 + 6
row_totals = add_the_rows(grid)

assert row_totals == expected_totals, f"Expected {expected_totals}, but got {row_totals}"

print("All tests passed!")
