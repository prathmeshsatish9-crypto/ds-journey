students = ["Rahul", "Priya", "Aryan", "Sneha"]
marks    = [82, 95, 71, 88]

# zip() pairs two lists together
report = {name: mark for name, mark in zip(students, marks)}
print(report)
# {'Rahul': 82, 'Priya': 95, 'Aryan': 71, 'Sneha': 88}

# With condition — only passing students
passing = {name: mark for name, mark in zip(students, marks)
           if mark >= 75}
print(passing)

# Transform values — add 5 to all marks
curved = {name: mark + 5 for name, mark in report.items()}
print(curved)