# marks = [45, 82, 91, 67, 55, 78, 38, 95]

# # map(function, iterable)
# # applies the function to EVERY element

# # Add 5 marks to everyone (grace marks)
# curved = list(map(lambda m: m + 5, marks))
# print("Original:", marks)
# print("Curved:  ", curved)

# # Convert to letter grades
# def to_grade(m):
#     if m >= 90: return "A"
#     elif m >= 75: return "B"
#     elif m >= 60: return "C"
#     else: return "F"

# grades = list(map(to_grade, marks))   # pass function by name, no ()
# print("Grades:", grades)

# # map with a normal function OR lambda — both work
# # Use named function when logic is complex
# # Use lambda when it's a quick one-liner


# def is_pass(grade):
#     if grade == "F":
#         return "Eligible for re-exam"
#     else:
#         return "Congratulation you are Passed...!" 
    
# pass_fail = list(map(is_pass,grades))
# print(pass_fail)



# marks = [45, 82, 91, 67, 55, 78, 38, 95]

# # filter(function, iterable)
# # keeps element only if function returns True

# passed  = list(filter(lambda m: m >= 60, marks))
# failed  = list(filter(lambda m: m < 60, marks))
# high_scorers = list(filter(lambda m: m >= 85, marks))

# print("Passed:", passed)
# print("Failed:", failed)
# print("High scorers:", high_scorers)

# # With a named function
# def is_distinction(m):
#     return m >= 75

# distinction = list(filter(is_distinction, marks))
# print("Distinction:", distinction)

prices = [120, 450, 89, 320, 1500, 75, 999, 200]

# Task 1: Use map() to apply 18% GST to every price
#         (multiply each by 1.18, round to 2 decimals)
# Task 2: Use filter() to keep only prices above 200
# Task 3: Use BOTH — first apply GST, then filter above 300
#         (chain map and filter together)


# Task1 

prices_wgst = list(map(lambda pr : pr*1.18 ,prices))
round = list(map(lambda pr : round(pr),prices_wgst))
print("Prices with 18% gst: ",prices_wgst)
print("After Rounded ",round)

#Task 2
above_price = list(filter(lambda pr : pr>=200,prices))
print(above_price)

# Task 3
both_ops = list(filter(lambda s: s >=300,list(map(lambda s:s*1.18,prices))))

print(both_ops)