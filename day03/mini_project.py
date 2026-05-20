# Build completely on your own
# Use lists, tuples, dicts, sets — all of today's concepts

database = {}   # start empty

# Build these 6 functions:

# 1. add_student(db, name, marks, city)
#    → adds student to database
#    → stores: marks list, average, grade, city
#    → grade: A=90+, B=75-89, C=60-74, F=below 60
def add_student(db,name,marks,city):
    avg = sum(marks)/len(marks)
    if avg >=90:
        grade = "A"
    elif avg >=75 and avg<=89:
        grade ="B"
    elif avg >=60 and avg <=74:
        grade = "C"
    else:
        grade = "F"
    
   
    db[name] = {"marks":marks,"avg":avg,"grade":grade,"city":city}
    
    

    
# 2. get_student(db, name)
#    → returns student info or "Not found"
def get_student(db,name):
    return db.get(name,'Not found')
    


# 3. top_students(db, n)
#    → returns names of top n students by average
# # db.items() gives you (name, info) pairsde
def top_students(db,n):
    sorted_students = sorted(db.items(), key=lambda x: x[1]["avg"], reverse=True)
    return [name for name, info in sorted_students[:n]]



# 4. students_by_city(db, city)
#    → returns all student names from that city
def students_by_city(db, city):
    return [name for name, info in db.items() if info["city"] == city]

# 5. class_summary(db)
#    → returns dict with:
#       total students, class average, highest avg, lowest avg
def class_summary(db):
    averages = [info["avg"] for name, info in db.items()]
    
    return {
        "total_students": len(db),
        "class_average":  round(sum(averages) / len(averages), 2),
        "highest_avg":    max(averages),
        "lowest_avg":     min(averages)
    }



# 6. unique_cities(db)
#    → returns set of all cities in database

def unique_cities(db):
    return {info["city"] for name, info in db.items()}
    

# Test it like this:
add_student(database, "Rahul", [85, 90, 78, 92], "Nagpur")

add_student(database, "Priya", [92, 95, 98, 91], "Mumbai")

add_student(database, "Aryan", [60, 55, 70, 65], "Nagpur")

add_student(database, "Sneha", [88, 82, 79, 91], "Pune")

add_student(database, "Karan", [45, 52, 48, 55], "Mumbai")



print(get_student(database, "Rahul"))
print(get_student(database, "Hitman"))

print(top_students(database, 3))
print(students_by_city(database, "Nagpur"))
print(students_by_city(database, "Mumbai"))
print(class_summary(database))
print(unique_cities(database))