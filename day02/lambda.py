# A normal function
def square(x):
    return x ** 2

# Exact same thing as a lambda
square = lambda x: x ** 2

print(square(5))    # 25

# Lambda syntax rule:
# lambda <parameters> : <expression to return>
# ONE line. ONE expression. No return keyword needed.

# More examples
add        = lambda x, y: x + y
is_even    = lambda x: x % 2 == 0
first_char = lambda s: s[0]

print(add(3, 4))           # 7
print(is_even(8))          # True
print(first_char("Rahul")) # R





# Sorting simple lists — you already know this
marks = [85, 42, 91, 67, 78]
marks.sort()
print(marks)

# But what about a list of tuples?
students = [
    ("Rahul", 8.2),
    ("Priya", 9.1),
    ("Aryan", 7.8),
    ("Sneha", 8.9)
]

# Python doesn't know HOW to sort this — you tell it with lambda
students.sort(key=lambda s: s[1])           # sort by CGPA (index 1)
print(students)                              # ascending

students.sort(key=lambda s: s[1], reverse=True)  # descending
print(students)                              # Priya first

# Sort by name length
students.sort(key=lambda s: len(s[0]))
print(students)



products = [
    ("Laptop", 75000, 4.2),
    ("Phone",  25000, 4.5),
    ("Tablet", 35000, 3.9),
    ("Watch",  15000, 4.7),
    ("Earbuds", 3000, 4.1)
]

# Each tuple → (name, price, rating)
# Task 1: Sort by price low to high
# Task 2: Sort by rating high to low
# Task 3: Sort by name alphabetically
# Task 4: Sort by price high to low, print only names using a loop.


# Task 1
products.sort(key= lambda s: s[1])
print(products)


# Task 2
products.sort(key= lambda s: s[2], reverse=True)
print(products)

# Task 3
products.sort(key= lambda s: s[0])
print(products)

products.sort(key = lambda s:s[1], reverse=True)

for i in products:
    print(i[0])