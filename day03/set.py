# Sets — unordered, no duplicates, fast lookup
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# Set operations — think Venn diagrams
print(a | b)    # union — all elements
print(a & b)    # intersection — common elements
print(a - b)    # difference — in a but not b
print(a ^ b)    # symmetric difference — not in both

# Most common DS use — removing duplicates
raw_data = [1, 2, 2, 3, 4, 4, 4, 5, 5]
clean = list(set(raw_data))
print(clean)    # [1, 2, 3, 4, 5] — duplicates gone

# Fast membership check
valid_cities = {"Mumbai", "Pune", "Nagpur", "Delhi"}
user_city = "Nagpur"
print(user_city in valid_cities)   # True — faster than list

batch_a = ["Rahul", "Priya", "Aryan", "Sneha"]
batch_b = ["Sneha", "Karan", "Priya", "Rohan"]


# Task 1: Find students in BOTH batches
print(list(set(batch_a)| set(batch_b)))

# Task 2: Find students in batch_a but NOT batch_b
print(list(set(batch_a)- set(batch_b)))

# Task 3: Find all unique students across both batches

# Task 4: A new list has duplicates — remove them using set


duplicates = ["Python", "SQL", "Python", "ML", "SQL", "Python"]

print(list(set(duplicates)))