lst = [i.lower() for i in ["Orange","Grape","Lemon","Apple"] if len(i) > 5]
print(lst)

lst2 = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow','Teapink']
lst2.pop(5)
del lst2[4]
lst2.remove('Red')
print(lst2)