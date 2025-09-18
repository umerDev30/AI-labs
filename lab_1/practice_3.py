#ex
#  y =list(map(lambda x: x * x, [1,2,3])) 
# print(y)

# map() is a built-in Python function that applies a function to each item in a list (or any iterable).
# lambda x: x * x is an anonymous function that returns the square of x.
# [1, 2, 3] is the list you're processing.
# list(...) converts the result of map() into an actual list (because map() returns a special iterable object).

# ex 1
# c = list(filter(lambda x: x>3, [1,2,3,4,5,6]))
# print(c)
# z = {x: x*x for x in [1,2,3,4,5]}
# print(z)

#ex 2
# nums = [1,2,3,4,5,6]

# num1 = [x + 1 for x in nums]
# print(num1)  

# num2 = [x for x in nums if x % 2 == 1]
# print(num2)

# num3 = [x + 1 for x in nums if x % 2 == 1]
# print(num3)

#ex 3
# a,b,c,d = 1,2,3,4
# print(f"Before swap a={a},b={b},c={c},d={d}")
# a,b,c,d = d,c,b,a
# print(f"After swap a={a},b={b},c={c},d={d}")

#ex 4
temperature = int(input("Enter the temperature: "))
unit = input("Enter unit(C/F): ").upper()

def temperature_conversion(temp,unit):
    if unit == "C":
        return (temp*9/5)+32
    elif unit == "F":
        return (temp-32)*5/9
    else:
        return None
    
print(f"The Given temperature is {temperature}°{unit}")
converted = temperature_conversion(temperature,unit)

if converted is not None:
    if unit == "C":
        print(f"Temperature is {converted:.2f}°F")
    elif unit == "F":
        print(f"Temperature is {converted:.2f}°C")
else:
    print("Invalid Unit!") 