operator = input("Please select: +, -, *. /: ")
num1 = float(input("Please enter a number: "))
num2 = float(input("Please enter a number: "))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    print(f"{operator} is Invalid")