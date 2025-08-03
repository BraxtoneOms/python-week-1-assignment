'''
Create a simple Python program that asks the user to input two numbers 
and a mathematical operation (addition, subtraction, multiplication, or division).
Perform the operation based on the user's input and print the result.
Example: If a user inputs 10, 5, and +, your program should display 10 + 5 = 15.
'''

number_1 = int(input("First No: "))
number_2 = int(input("Second No: "))

operation = input("Operation (+, -, *, /): ")

# Basic Calculator Program

if operation == '+':
    result = number_1 + number_2
    print(f"{number_1} + {number_2} = {result}")
elif operation == '-':
    result = number_1 - number_2
    print(f"{number_1} - {number_2} = {result}")
elif operation == '*':
    result = number_1 * number_2
    print(f"{number_1} * {number_2} = {result}")
elif operation == '/':
    if number_2 != 0:
        result = number_1 / number_2
        print(f"{number_1} / {number_2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter one of +, -, *, or /.")

