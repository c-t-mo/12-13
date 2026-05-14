# main.py (ver2)

print("=== Simple Calculator ===")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

op = input("Choose operator (+, -, *, /): ")

if op == "+":
    result = a + b
elif op == "-":
    result = a - b
elif op == "*":
    result = a * b
elif op == "/":
    result = a / b if b != 0 else "Error: division by zero"
else:
    result = "Invalid operator"

print("Result =", result)