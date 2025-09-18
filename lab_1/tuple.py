#ex 1
numbers = (1,2,3,4,5)
a,b,c,d,e=numbers 
print(a)
print(b)
print(c)
print(d)
print(e)

#ex 2
numbers = (1,2,3,4,5)
a,*c,e=numbers 
print(a)
print(c)
print(e)

#ex3
nested_tuple = ((1,2,4,5),(8,3,5,7),(0,1,4,5))
for subtuple in nested_tuple:
    for item in subtuple:
        print(item, end =" ")
    print("w")    
