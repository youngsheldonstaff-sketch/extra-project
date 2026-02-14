# 1. Start with an existing tuple
original_tuple = ("Alpha", "Beta", "Gamma")
print(f"Original Tuple: {original_tuple}")

# 2. Accept 3 numbers from the user
new_numbers = []
for i in range(3):
    num = float(input(f"Enter number {i+1} to add: "))
    new_numbers.append(num)

# 3. Convert the list to a tuple and concatenate
# We use the '+' operator to join two tuples together
updated_tuple = original_tuple + tuple(new_numbers)

# 4. Print the final result
print("\nUpdated Tuple:")
print(updated_tuple)