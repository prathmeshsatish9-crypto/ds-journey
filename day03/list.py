# You know lists. Today we go deeper.
# marks = [85, 92, 78, 91, 88, 76, 95, 83]

# # Slicing — used constantly in ML for train/test splits
# print(marks[0:3])      # first 3
# print(marks[-3:])      # last 3
# print(marks[::2])      # every 2nd element
# print(marks[::-1])     # reversed

# # Useful list methods
# marks.append(89)        # add to end
# marks.insert(0, 70)     # add at index 0
# marks.remove(70)        # remove by value
# popped = marks.pop()    # remove and return last
# marks.sort()            # sort in place
# sorted_copy = sorted(marks, reverse=True)  # new sorted list

# print(marks)
# print(sorted_copy)

# # Checking membership — used in filtering
# print(85 in marks)       # True
# print(100 in marks)      # False



students = [
    ("Rahul",  [85, 90, 78, 92]),
    ("Priya",  [92, 95, 98, 91]),
    ("Aryan",  [60, 55, 70, 65]),
    ("Sneha",  [88, 82, 79, 91]),
    ("Karan",  [45, 52, 48, 55])
]

# Task 1: Print last 3 students using slicing
# print(students[-3:])


# Task 2: Unpack each tuple in a loop → print name + average
for i in students:
    Avg = f"{i[0]} :{sum(i[1])/len(i[1])}"
    print(Avg)
# Task 3: Sort students by average (highest first) using sorted + lambda

students.sort(key=lambda s :sum(s[1])/len(s[1]),reverse=True)
print(students)
