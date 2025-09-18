
#task 2
# ex 1

# words = ['abc', 'xyz', 'aba', '1221']
# count = 0

# for word in words:
#     if len(word) >= 2 and word[0] == word[-1]:
#         count += 1

# print("Count is ", count)

#ex2
print(dir(dict))#The dir() function in Python returns a list of all the attributes and methods of an object.

students = {"name":"Umer","City":"Karachi","University":"KU"}
for keys in students.keys():
    print(keys)

students = {"name":"Umer","City":"Karachi","University":"KU"}
for values in students.values():
    print(values)

students = {"name":"Umer","City":"Karachi","University":"KU"}
for items in students.items():
    print(items)
    
        
#ex3 
dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50, 6:60}
merged_dict ={**dic1,**dic2,**dic3}
print(merged_dict)
#The ** operator unpacks each dictionary’s key-value pairs into the new dictionary.