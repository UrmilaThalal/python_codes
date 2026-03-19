#sequence of characters
name = "urmila"
city = "kathmandu"
print(name[0])
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title()) # len()

#data strucuture in python
#list
mylist = [1,2.98,3,4,"python",True]
#accessing list 
print(mylist[0])
#add element in list
mylist.append("coderush")   
print(mylist)
#insert element in list 
mylist.insert(2,"programming")
print(mylist)
#remove element from list
mylist.remove(2.98)
print(mylist)

#loop through list
for item in mylist:
    print(item)

#tuple immutable list
gpsValues = (27.1212, 85.3232)
print(gpsValues[0])

#dictionary
intro = {"name":"urmila", "age": 21, "city": "kathmandu"}
print(intro["name"])
#add element in dictionary
intro["profession"] = "student"

intro["profession"] = "student"
print(intro.get("profession"))
intro["age"] = 21
print(intro.get("age"))
#remove element from dictionary
del intro["city"]
print(intro)
intro.pop("profession")
print(intro)
#loop through dictionary
for key in intro:
    print(key, intro[key])

for key, value in intro.items():
    print(key, value)

#.keys() 

student = {
    "name": "urmila",
    "age": 20,
    "city": "Kathmandu"
}

for key in student:
    print(key)
#.values() 
for value in student.values():
    print(value)
#get() method
#update() method
#clear() method













#set only unique values
print("######################### sets ")
myset = {1,2,3,4,5}
print(myset)
myset.add(6)
print(myset)
myset.remove(3)
print(myset)    

list1 = [1,2,3,4,5,5]
print(list1)
myset_from_list = set(list1) 
print(myset_from_list)

list , dictionary  ,tuple set
#duplicate values in list. eg - shopping list 
#indexing in list and tuple
#key value pair in dictionary , example - student data in college 
#immutable in tuple , example - gps coordinates of a place
#unique values in set example - guest list in events