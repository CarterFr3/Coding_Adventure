# Learn how to print a grid using a for loop inside another for loop


grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]


def print_the_grid(grid: list[list[int]]) -> None:
    # Print the grid so it looks like this:
    #
    # 1 2 3
    # 4 5 6
    # 7 8 9
    #
    # Hint: print(5, end=" ") prints a 5 and stays on the same line
    # Hint: print() with nothing inside moves to the next line

    ### Your code here
    for list in grid: # Reiterates the rows
        for nums in list: # Looks as the values in the rows within the grid
            print(nums, end=" ") # Prints each row and uses end= as a new line
        print() # Works in conjunction with end=" " to print a new line



    ### End of your code
    return


# There is no test for this one - run it and check that it looks like the grid above
print_the_grid(grid)
