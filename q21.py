def calculate_factorial(n):
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    return factorial

num = int(input("Enter number: "))
print (f"Factorial = {calculate_factorial(num)}")