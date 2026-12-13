# Learn how to use a for loop inside another for loop


grid = [
    [1, 2, 3],
    [4, 5, 6],
]


def add_the_rows(grid: list[list[int]]) -> list[int]:
    row_totals = []

    # Add up each row on its own, and put each row's total in the row_totals list
    # The grid is a list of rows, and each row is a list of numbers
    # Use one for loop to go through the rows, and another inside it to go through the numbers
    # Try not to use sum()
    # Hint: each row needs its own total that starts at 0

    ### Your code here



    ### End of your code

    return row_totals


expected_totals = [6, 15]  # 1 + 2 + 3 and 4 + 5 + 6
row_totals = add_the_rows(grid)

assert row_totals == expected_totals, f"Expected {expected_totals}, but got {row_totals}"

print("All tests passed!")
