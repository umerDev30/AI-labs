
# ex 1
# number = [2,4,6,8,10]

# square = list(map(lambda x:x**2,number))
# cube = list(map(lambda x:x**3,number))

# print(square)
# print(cube)

# extra
# palindrome = lambda x : x == x[::-1]

# input = input("Enter a string: ")
# if palindrome(input):
#     print("Palindrome")
# else:
#     print("Not palindrome")

#ex 2
# check = lambda x: x.startswith('p')
# print(check("people"))  

#ex 3

# from datetime import datetime

# now = datetime.now()

# year   = (lambda x: x.year)(now)
# month  = (lambda x: x.month)(now)
# day    = (lambda x: x.day)(now)
# time   = (lambda x: x.strftime("%H:%M:%S"))(now)

# print(year)
# print(month)
# print(day)
# print(time)

#ex 4
# with open("city_details.txt", "w") as file:
#     for i in range(2):
#         city = input("City: ")
#         pop = input("Population: ")
#         mayor = input("Mayor: ")
#         file.write(f"{city},{pop},{mayor}\n")

#ex5 
# with open("student.txt", "a") as file:
#     file.write("Now we are AI students\n")

#ex 6

#1
import math
num = 16
print(f"Square root of{num} is {math.sqrt(num)}")

# 2
import random
print(f"Random number from 1-10: {random.randint(1, 10)}")


# 3
import glob #Finds all .txt files in folder
print("All .txt files in this folder:", glob.glob("*.txt"))

