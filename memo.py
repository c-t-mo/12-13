# main.py (ver4)

print("=== Simple Calculator ===")

history = []

while True:
    print("\n1: Calculate")
    print("2: Show history")
    print("0: Exit")

    choice = input("Select: ")

    if choice == "0":
        print("Bye!")
        break

    elif choice == "2":
        print("\n=== History ===")
        if not history:
            print("No history yet")
        else:
            for h in history:
                print(h)

    elif choice == "1":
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
                    result = "Error"
                else:
                    result = a / b
            else:
                result = "Invalid operator"

            record = f"{a} {op} {b} = {result}"
            print("Result:", result)

            history.append(record)

        except ValueError:
            print("Error: invalid input")