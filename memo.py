# main.py (ver3)

print("=== Simple Calculator ===")

while True:
    print("\n1: Calculate")
    print("0: Exit")

    choice = input("Select: ")

    if choice == "0":
        print("Bye!")
        break

    if choice == "1":
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            op = input("Operator (+, -, *, /): ")

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                if b == 0:
                    result = "Error: division by zero"
                else:
                    result = a / b
            else:
                result = "Invalid operator"

            print("Result =", result)

        except ValueError:
            print("Error: please enter valid numbers")