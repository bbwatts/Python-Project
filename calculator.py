first_number = float(input("Enter the first number: "))
operator = str(input("Enter the operator (+, -, *, /): "))
second_number = float(input("Enter the second number: "))

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    if second_number == 0:
        print("Error: Division by zero is not allowed.")
        result = None
    else:
        result = first_number / second_number
else:
    print("Error: Invalid operator.")

if result is not None:
    print("The result is:", result)