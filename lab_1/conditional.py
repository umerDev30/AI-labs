#ex 1
# username_stored = "Admin"
# userpassword_stored = "123"

# username = input("Enter your username:")
# password = input("Enter your password:")
# if username == username_stored:
#     if password == userpassword_stored:
#         print("Login Successful")
#     else:
#          print("Login Unsuccessful")   
# else:
#     print("User not found.")         

#ex 2
service = int(input("Enter your years of service:"))
salary = float(input("Enter your current salary:"))
rating = float(input("Enter your performance rating (1.0 - 5.0):"))
bonus = 0
def bonus_calculation(service,salary,rating):
    if rating >= 4.5:
        if service > 10:
            bonus = salary * 20/100
        elif service > 5:
            bonus = salary * 15/100
        else:
            bonus = salary * 10/100
    elif rating >= 3.5:
        if service > 10:
            bonus = salary * 15/100
        elif service > 5:
             bonus = salary * 10/100
        else:
             bonus = salary * 5/100
    else:
        bonus = 0
    return bonus    

bonus_salary = bonus_calculation(service,salary,rating)
print("Bonus Salary: ${:.2f}".format(bonus_salary))       