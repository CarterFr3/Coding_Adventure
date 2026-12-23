# Learn where a variable "lives" (its scope) and how to get values in and out of a function
#
# For each step, PREDICT what will print BEFORE you run it. Write your guess, then run it and check.


# Step 1: A variable made inside a function only exists while that function is running.
# When the function ends, the variable is thrown away.

def make_secret() -> None:
    secret = 42


make_secret()
# print(secret)   # <--  the # at the start of this line and run it. What error do you get?

# Your prediction / what actually happened:
# > Prediction was that it would not say it is not defined / Not defined


# Step 2: Fix make_secret so the 42 can be used outside the function
# Hint: the only way out of a function is the return statement

def make_secret_fixed() -> int:
    ### Your code here
    secret = 42
    return secret
    



    ### End of your code
    return 0


my_secret = make_secret_fixed()
assert my_secret == 42, f"Expected 42, but got {my_secret}"


# Step 3: Predict what this prints

def add_one(count: int) -> int:
    count = count + 1
    print("inside the function, count is", count)
    return count
    


count = 0
add_one(count)
print("outside the function, count is", count)

# Your prediction:
# > Not really sure
# Why are they different? (Hint: the count inside the function is a brand new variable that just
# happens to have the same name. Changing it doesn't change the one outside.)
# > 


# Step 4: Change ONE line in this function so that score ends up as 15
# Hint: add_one returned its answer in Step 3, but nobody caught it. Catch it with =

def play_round(score: int) -> int:
    points = 5

    ### Your code here
    add_points(score, points)
    score = add_points(score, points) # I guess it works
 



    ### End of your code

    return score


def add_points(score: int, points: int) -> int:
    return score + points


final_score = play_round(10)
assert final_score == 15, f"Expected 15, but got {final_score}"

print("All tests passed!")
