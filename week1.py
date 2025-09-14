# Simple calculator with delete option

def calculator():
    num1 = int(input("Enter the first integer: "))
    num2 = int(input("Enter the second integer: "))
    operation = input("Choose an operation (+, -, *, /, del): ")

    if operation == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operation == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")git init

    elif operation == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Division by zero is not allowed.")
    elif operation == 'del':
        to_delete = int(input(f"Which value do you want to delete? ({num1} or {num2}): "))
        if to_delete == num1:
            print(f"{num1} deleted. Remaining value: {num2}")
        elif to_delete == num2:
            print(f"{num2} deleted. Remaining value: {num1}")
        else:
            print("Value not found.")
    else:
        print("Invalid operation. Please enter +, -, *, /, or del.")

calculator()