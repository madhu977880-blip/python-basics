"""Simple calculator for the Week 1 Python Basics project."""

try:
    first_number = float(input("Enter the first number: "))
    operator = input("Enter an operator (+, -, *, /): ").strip()
    second_number = float(input("Enter the second number: "))

    if operator == "+":
        result = first_number + second_number
        print("Answer:", result)
    elif operator == "-":
        result = first_number - second_number
        print("Answer:", result)
    elif operator == "*":
        result = first_number * second_number
        print("Answer:", result)
    elif operator == "/":
        if second_number == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = first_number / second_number
            print("Answer:", result)
    else:
        print("Error: Invalid operator. Please use +, -, *, or /.")

except ValueError:
    print("Error: Please enter valid numbers.")
