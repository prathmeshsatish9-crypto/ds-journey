marks = [45, 82, 91, 67, 55, 78, 38, 95]

# Old way
squares = []
for x in range(1, 6):
    squares.append(x ** 2)

# List comprehension — same, one line
# Pattern: [expression  for item in iterable]
squares = [x ** 2 for x in range(1, 6)]
print(squares)   # [1, 4, 9, 16, 25]

# With condition — replaces filter()
passed = [m for m in marks if m >= 60]
print(passed)

# Transform + condition together
curved_passed = [m + 5 for m in marks if m >= 55]
print(curved_passed)


temperatures_c = [0, 10, 20, 30, 37, 100]

# Task 1: Convert all to Fahrenheit using list comprehension
#         Formula: F = (C × 9/5) + 32

Fahrenhenit = [c*(9/5)+32 for c in temperatures_c]
print(Fahrenhenit)


# Task 2: Build a dict {celsius: fahrenheit} for each temp

dict = {celcius: Fah for celcius, Fah in zip(temperatures_c,Fahrenhenit)}
print(dict)


# Task 3: Filter only temps above 50°F from Task 1
dict2 = {celcius: Fah for celcius, Fah in zip(temperatures_c,Fahrenhenit) if Fah>=50}
print(dict2)