# Variables Example

name = "Jay"
age = 19
college = "Sankalchand Patel University"

print("My name is", name)
print("My age is", age)
print("My college is", college)

#loops in python

# For Loop Example

for i in range(1, 6):
    print(i)

# While Loop Example

count = 1

while count <= 5:
    print(count)
    count = count + 1

#functions

# Function Example

def add(a, b):
    result = a + b
    return result

answer = add(10, 20)

print("Addition:", answer)

def greet():
    print("Welcome to Python!")

greet()
greet()

#list

# List Example

subjects = [
    "Python",
    "Mathematics",
    "Artificial Intelligence",
    "Database",
    "Statistics"
]

print(subjects)
print(subjects[0])
print(subjects[2])

#operation of list

subjects = ["Python", "AI", "ML"]

# Add item
subjects.append("Deep Learning")

# Remove item
subjects.remove("ML")

# Access item
print(subjects[0])

# Total items
print(len(subjects))

print(subjects)