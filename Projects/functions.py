def greet(name,age):
    message = f"Hello {name} !! You Are {age} Years Old"
    return message
def calculate_stats(a,b):
    total = a+b
    average=total/2
    return total , average

#Execute Functions
user_name = input("What's Your Name? ")
user_age = int(input("How Old Are You? "))

#Calling Functions
result = greet(user_name,user_age)
print(result)
#Use Secondary Function
sum_result , avg_result = calculate_stats(10, 20)
print(f"Sum: {sum_result} - Average: {avg_result}")

