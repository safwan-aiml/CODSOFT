# Advanced Calculator by Safwan

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b if b != 0 else "Error: Cannot divide by zero"
def percentage(a, b): return (a / b) * 100 if b != 0 else "Error"

print("=== Safwan's Calculator ===")
print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Percentage")

while True:
    option = input("Enter choice (1-5): ")
    if option in ('1', '2', '3', '4', '5'):
        try:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        if option == '1': print(f"Result: {add(x, y)}")
        elif option == '2': print(f"Result: {subtract(x, y)}")
        elif option == '3': print(f"Result: {multiply(x, y)}")
        elif option == '4': print(f"Result: {divide(x, y)}")
        elif option == '5': print(f"Result: {percentage(x, y)}%")

        again = input("Calculate again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for using Safwan's Calculator!")
            break
    else:
        print("Invalid choice.")