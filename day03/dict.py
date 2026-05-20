# student = {
#     "name": "Rahul",
#     "age": 21,
#     "cgpa": 8.9,
#     "city": "Nagpur",
#     "skills": ["Python", "SQL", "ML"]
# }

# # Safe access — never crash on missing keys
# print(student.get("name"))           # Rahul
# print(student.get("salary"))         # None — no crash
# print(student.get("salary", 0))      # 0 — default value

# # Adding + updating
# student["email"] = "rahul@gmail.com"  # add new key
# student["cgpa"] = 9.1                 # update existing

# # Removing
# removed = student.pop("age")          # removes and returns
# print(removed)                        # 21

# # Looping — 3 ways
# for key in student:                   # keys only
#     print(key)

# for value in student.values():        # values only
#     print(value)

# for key, value in student.items():    # both — most common
#     print(f"{key}: {value}")

# # Check if key exists
# print("cgpa" in student)              # True
# print("salary" in student)            # False



# Real data is always nested — get comfortable with it
# classroom = {
#     "Rahul": {"marks": [85, 90, 78], "city": "Nagpur",  "passed": True},
#     "Priya": {"marks": [92, 95, 98], "city": "Mumbai",  "passed": True},
#     "Aryan": {"marks": [45, 52, 48], "city": "Pune",    "passed": False},
# }

# # Accessing nested values
# print(classroom["Rahul"]["city"])           # Nagpur
# print(classroom["Priya"]["marks"][0])       # 92 — first mark

# # Loop through nested dict
# for name, info in classroom.items():
#     avg = sum(info["marks"]) / len(info["marks"])
#     status = "PASS" if info["passed"] else "FAIL"
#     print(f"{name} | Avg: {avg:.2f} | {status}")



products = {
    "Laptop":   {"price": 75000, "stock": 10, "rating": 4.2},
    "Phone":    {"price": 25000, "stock": 0,  "rating": 4.5},
    "Earbuds":  {"price":  3000, "stock": 15, "rating": 4.1},
    "Keyboard": {"price":  2500, "stock": 20, "rating": 3.8},
}

# Task 1: Print only in-stock products with their price
for prod, info in products.items():
    if info["stock"]>0:
        print(f"{prod}: {info["price"]}")
    

# Task 2: Find the most expensive product using max() + key
most_expensive = max(products, key=lambda name: products[name]["price"])
print(most_expensive)


# task 3
products["Mouse"] = {"price": 1500, "stock": 25, "rating": 4.0}
print(products)

# Task 4
dict = {name : {**info,"price":info["price"]-(info["price"]*10)/100} for name,info in products.items()}
print(dict)