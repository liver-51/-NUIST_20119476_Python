# Add Two Numbers in Python
# Author: Zhang Liwen
# Using a function
def add(a, b):
    # converting input to float and adding
    result = float(a) + float(b)
    return result

# taking user input
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
print("Sum:", add(num1, num2))
