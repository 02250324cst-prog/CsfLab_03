print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = int(input("Enter choice: "))
num1, num2 = map (int, input("Enter two numbers: ").split())

if choice == 1:
    print(f"Sum = {num1 + num2}")
elif choice == 2:
    print(f"Difference = {num1 - num2}")
elif choice == 3:
    print(f"Product = {num1 * num2}")
elif choice == 4:
    if num2 != 0:
        print(f"Quotient = {num1 / num2}")
    else:
        print("Error: Division by zero")
else:
    print("Invalid choice")