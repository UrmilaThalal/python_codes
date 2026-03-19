#A lambda function is a small anonymous function (no name)

# Normal function
def add(a, b):
    return a + b

print(add(5, 3))

# Lambda version
add = lambda a, b: a + b
print(add(5, 3))
#square number
square = lambda x: x * x
print(square(6))

#looping in list
numbers = [1, 2, 3, 4]
for num in numbers:
    print(num)
# using enumerate
    for i, num in enumerate(numbers):
     print(i,num)

    #Iterating Dictionary
    student = {"name": "Ram", "age": 20}

for key, value in student.items():
    print(key, value)
    #sorted() Function Used to sort any iterable.
    nums = [5, 2, 9, 1]
print(sorted(nums))  #output:[1, 2, 5, 9]

#Descending Order
print(sorted(nums, reverse=True))

#Sort by Key (Age)
students = [("Ram", 20), ("Shyam", 18), ("Hari", 22)]

sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

#filter() Function Used to filter elements based on condition
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  #output:[2, 4, 6]

#without lambda
def is_even(x):
    return x % 2 == 0

print(list(filter(is_even, numbers)))

#map() Function Used to apply a function to all elements.
#Syntax:map(function, iterable)
numbers = [1, 2, 3, 4]

squared = list(map(lambda x: x**2, numbers))
print(squared)  #output:[1, 4, 9, 16]

#map() with Multiple Iterables
a = [1, 2, 3]
b = [4, 5, 6]

result = list(map(lambda x, y: x + y, a, b))
print(result) #output:[5, 7, 9]

#lambda with map()
numbers = [1, 2, 3, 4]

result = list(map(lambda x: x * 2, numbers))
print(result)    #output:[2, 4, 6, 8]

#lambda with filter()
numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))
print(even) #output:[2, 4, 6]

#lambda with sorted
students = [
    ("Ram", 20),
    ("Shyam", 18),
    ("Hari", 22)
]

sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)
#Convert to Uppercase
names = ["ram", "shyam", "hari"]

upper_names = list(map(lambda x: x.upper(), names))
print(upper_names)
#filtered students who passed
students = [
    {"name": "Ram", "marks": 80},
    {"name": "Shyam", "marks": 50}
]

passed = list(filter(lambda s: s["marks"] >= 60, students))
print(passed)
#lambda with multiple conditions
check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(5))

#lambda returning multiiple values
calc = lambda x: (x, x**2, x**3)

print(calc(3)) #outputt:(3, 9, 27)

#nested lambda
multiply = lambda x: lambda y: x * y

result = multiply(5)(3)
print(result) #output:15
