
import math

print("Simple Calculator")
print("Operators: +  -  *  /  ^ (power)")

while True:
    operator = input("\nEnter operator (or q to quit): ").strip()

    if operator == "q":
        print("Goodbye!")
        break

    if operator not in ["+", "-", "*", "/", "^"]:
        print("Error: Invalid operator.")
        continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if operator == "+":
            result = a + b

        elif operator == "-":
            result = a - b

        elif operator == "*":
            result = a * b

        elif operator == "/":
            result = a / b

        elif operator == "^":
            result = math.pow(a, b)

        print("Result:", result)

    except ValueError:
        print("Error: Please enter numbers only.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except OverflowError:
        print("Error: Result is too large.")
