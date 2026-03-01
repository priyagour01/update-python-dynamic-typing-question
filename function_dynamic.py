# function with dynamic typing

def show(value):
    print(value, type(value))

show(10)
show("Hello")
show([1,2])

# user input type
# x = input("Enter number: ")
# print(type(x))  #Input always returns string.

# loop i dynamic type
x = 1
for i in range(3):
    x = str(x)
    print(type(x))

# boolean behavior
x = 0
x = bool(x)
print(x)

# dictionary to list
x = {"a":1, "b":2}
x = list(x)
print(x, type(x))
