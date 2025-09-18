#ex 1
# num = int(input("Enter a number: "))
# if num >= 0:
#     print(f"Square root of {num} is ", num**(1/2))
# else:
#     print(f"{num} is invalid input")
# print("Happy Squaring")        

print("**********************")

#ex 2
# inverse = int(input("Enter a number: "))

# if inverse == 1:
#     inverse = 0
#     print(inverse)
# elif inverse == 0:
#     inverse = 1
#     print(inverse)
# else:
#     print("Invalid input")

print("**********************")

# ex 3

# num = int(input("Enter a number (10-20): "))
# if num >= 10 and num <= 20:
#     print("Hola")
# else:
#     print("Ni hao")    

print("**********************")

#ex 4
# num = int(input("Enter a number (10-20): "))
# if num >= 10 and num <= 20 or num >= 30 and num <= 40  :
#     print("Fc Barcelona")
# else:
#     print("Real Madrid")
    
print("**********************")

#ex 1 (Loop)

# i = 0
# while i < 100:
#     print("United States of Pakistan")
#     i = i +1

print("**********************")

# ex 2
# i = 100
# while i >= 1:
#   print("Biryani")
#   i = i - 1

print("**********************")

# ex 3
# positive = 0
# negative = 0

# count = int(input("How many numbers you want? "))

# i = 1 
# while i <= count: 
#     num = int(input("Enter number: "))
#     if num > 0:
#         positive = positive + 1
#     elif num < 0:
#         negative = negative + 1
#     else:
#         print("0 is a Neutral Number")    
#     i = i + 1

# print("Number of Positive:", positive)
# print("Number of Negative:", negative)

print("**********************")

# ex 4

# letter = input("Enter a small letter : ").lower()
# i = 't'
# while letter != i:
#    print("try again")
#    letter = input("Enter a letter: ")
# print("Cheetah")   

print("**********************")

# ex 5

# dcm = float(input("Enter depth of cube: "))
# hcm = float(input("Enter height of cube: "))
# wcm = float(input("Enter width of cube: "))

# def vol_calculator(dcm,hcm,wcm):
#    volume = wcm*dcm*hcm
#    return volume

# vol = vol_calculator(dcm,hcm,wcm)
# print(f"{vol} cm3")
# if vol >= 1 and vol <= 10:
#    print("Extra Small")
# elif vol >= 11 and vol <= 25:
#    print("Small")
# elif vol >= 26 and vol <= 75:
#    print("Medium") 
# elif vol >= 76 and vol <= 100:
#    print("large")
# elif vol >= 101 and vol <= 250:
#    print("Extra Large")
# elif vol >= 251:
#    print("Extra Extra Large")   
# else:
#    print("Invalid inputs")        

print("**********************")

#ex 6

# working_hours = float(input("Enter working hours of the worker: "))
# if working_hours >=2 and working_hours <=3 :
#     print("highly efficient.")
# elif working_hours >3 and working_hours< 4:
#     print("improve speed.")
# elif working_hours >=4 and working_hours <= 5:
#     print("needs training.")
# elif working_hours > 5:
#     print("leave the company.")
# else:
#     print("Invalid input.")

print("**********************")

#ex7
# pwd = input("Enter your password: ")
# stored_pwd = "elephant123"
# if pwd == stored_pwd:
#     print("Welcome!")
# else:
#     print("I don’t know you")    

print("***********^^$^^***********")

#exercise 2
#part 1 output: 2 1 0 -1 (-1 because we sub then printed n)
#part 2 output: infinite loop because condition will be always true

#part 3
# countries = ['Canada', 'USA', 'Mexico', 'Australia']
# for i in countries:
#     print(i)

#part 4
# for i in range(0,101):
#     print(i)

#part 5
# for i in range(1, 11):
#     print(f"{2} x {i} = {2 * i}")

#part 6
# for i in range(10,0,-1):
#     print(i)

#part 7
# even = [i for i in range(1,11) if i % 2 == 0]
# print(even)

#part 8
# sum = 0
# for i in range(100,201):
#     sum = sum + i
# print(sum)    

#ex 3 part 1
# countries = ["Canada","USA","Mexico"]
# i = 0
# while i< len(countries):
#     print(countries[i])
#     i = i + 1

#part 2
#forloop is used when we know number of iterations and while loop is used when we do not know number of iterations.

#part 3
# i = 1
# sum = 0
# while i <= 10:
#     sum = sum + i
#     i = i + 1
# print(sum)   

#part 4
# yes for loop can be used inside while loop
# i = 0
# while i < 3:
#     for j in range(3,0,-1):
#         print(f"i = {i} and j = {j}")
#     i = i + 1

