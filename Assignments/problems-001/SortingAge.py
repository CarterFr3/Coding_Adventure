
inputs = [
    {"id": 1, "name": "Alice", "age": 30},
    {"id": 2, "name": "Bob", "age": 25},
    {"id": 3, "name": "Charlie", "age": 35},
    {"id": 4, "name": "Alice", "age": 32},
    {"id": 5, "name": "Bob", "age": 12},
    {"id": 6, "name": "Charlie", "age": 60},
]

def sort_by_age(inputs: list[dict]) -> list[dict]:
    outputs = []

    # Read the inputs and sort them in ascending order by age
    # This problem should only require for loops, if statements, and variables

    ### Your code here
    for _ in range(len(inputs)):
        smallest = None # Sees if smallest is None
        for person in inputs: # Run through inputs
            if person in outputs:
                continue # Skip if nothing in output
            if smallest is None or person["age"] < smallest["age"]:
                smallest = person # New "champ" is declared/replaced
        outputs.append(smallest)


    ### End of your code

    return outputs

expected_ids = [5, 2, 1, 4, 3, 6]  # Expected order of IDs after sorting by age
outputs = sort_by_age(inputs)
print([output["id"] for output in outputs])

for i, output in enumerate(outputs):
    assert output["id"] == expected_ids[i], f"Expected ID {expected_ids[i]}, but got {output['id']}"

print("All tests passed!")


