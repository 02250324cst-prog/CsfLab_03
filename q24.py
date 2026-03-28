def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a,  b): return a / b if  b != 0 else "Error: Div by zero"

while True:
    print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter choice: ")

    if choice == '5':
        print("Exiting program.")
        break
    if choice in('1', '2', '3', '4' ):
        nums = input("Enter two numbers:").split()
        num1, num2 = float(nums[0]), float(nums[1])

        if choice =='1':
            print(f"Sum = {add(num1, num2)}")
        elif choice == '2':
            print(f"Difference = {subtract(num1, num2)}")
        elif choice == '3':
            print(f"Product = {multiply(num1, num2)}")
        elif choice == '4':
            print(f"Quotient = {divide(num1, num2)}")
    else:
        print("Invalid choice")
