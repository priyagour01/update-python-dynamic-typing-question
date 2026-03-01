# Dynamic typing means you don't need to declear the data type of a variable.
# python automatically determines the type at runtime.

# dynamic typing ka matlab h ki variable ka typr pehle se declare karne ki jarurat nhi hoti python
# runtime pr khud type decide karta h

# x = 10
# # x = "Hello"
# print(x)
# print(type(x))

x = 5
print(x, type(x))

x = "Hello"
print(x, type(x))

x = [1,2,3]
print(x, type(x))

x = {"name":"priya"}
print(x, type(x))

a = 6.6
print(a, type(a))

# change type multiple type
a = 100
a = "Python"
a = True
print(a, type(a))

# addition behavior
x = 10
y = "20"
# print(x + y)  #Error → TypeErro Because int + string not allowed.
print(x + int(y))

# list to string
x = [1,2,3]
x = str(x)
print(x, type(x))

