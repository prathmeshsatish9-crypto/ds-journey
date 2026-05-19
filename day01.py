def greet(name):
    msg = f"Hello ,{name}!"
    return msg


result = greet("Prachi")
print(result)

def greet2(name):
    msg = f"Hello {name}"

print(greet2("Rahul"))


# def introduce(name, city = "Nagpur",age = 20):
#     intro = f"I am {name}, {age} years old from {city}"
#     return intro

# print(introduce("Priya"))
# print(introduce("Rahul","Pune",19))
# print(introduce("Amit","Delhi"))

# #key word argument doesnt matter
# print(introduce(city = "Mumbai",name="Prathmesh"))

# def min_max(numbers):
#     return min(numbers), max(numbers)   # returns a tuple

# low, high = min_max([45, 92, 78, 61, 88])
# print(f"Lowest: {low}, Highest: {high}")

# Write a function bmi_calculator(weight_kg, height_m) 
# that returns the BMI and a category string: "Underweight", "Normal", "Overweight". Formula: BMI = weight / height²

# def bmi_caculator(weight_kg, height_m):
#     BMI = weight_kg/height_m**2
#     if BMI >18.5 and BMI < 24.9:
#         return f"The bmi is {BMI} and it is Normal"
#     elif BMI < 18.5:
#         return f"The bmi is {BMI} and it is Underwight" 
#     elif BMI > 24.9:
#         return f"The bmi is {BMI} and it is Overwight"
    
    

# print(bmi_caculator(35,1.58))


# def average(numbers):
#     avg = sum(numbers)/len(numbers)
#     return avg

# def get_grade(averege):
#     if averege>=90:
#         return "A"
#     elif averege>=75:
#         return "B"
#     elif averege>=60:
#         return "C"
#     else:
#         return "F"
    
# def report_card(name, marks):
#     avg = average(marks)
#     grade = get_grade(avg)
#     return f"name: {name}| avg : {avg} | grade: {grade}"


# print(report_card("Prathmesh",[70,69,65,42,80,80]))


def sum_of_scores(*score):
    sums = sum(score)
    return sums

print(f"Sum of scores {sum_of_scores(45,67)}")

def describe_student(**detail):
    for key,value in detail.items():
        print(f"{key}: {value}")

describe_student(name="Prachi", age = 18, degree= "Agri")

def summarie(*numbers):
    sum_ = sum(numbers)
    max_ = max(numbers)
    avg_ = sum_/len(numbers)
    size_ = len(numbers)
    min_ = min(numbers)
    
    return {
        "min": min_,
        "max": max_,
        "avg": avg_,
        "size":size_,
        "sum" : sum_   }



print(summarie(23,87,5,76,76))





