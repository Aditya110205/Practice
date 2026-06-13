# Correct way to convert input text into an integer
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # Removed quotes to check the variable value
    if b == 0:
        return "Cannot divide by zero"
    else:
        return a / b

# Executing and printing the results
print(f"Addition: {add(a, b)}")
print(f"Subtraction: {subtract(a, b)}")
print(f"Multiplication: {multiply(a, b)}")
print(f"Division: {divide(a, b)}")

