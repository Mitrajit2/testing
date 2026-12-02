# This program asks for your name and two numbers, then adds them together.

# 1. Get user input
name = input("Enter your name: ")
print(f"Hello, {name}! Let's do some math.")

# 2. Get two numbers (converted to integers)
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # 3. Perform addition
    result = num1 + num2

    # 4. Display the result
    print(f"The sum of {num1} and {num2} is: {result}")
except ValueError:
    print("Oops! Please enter valid whole numbers.")
print("this is test lines")
print("this in development branch")