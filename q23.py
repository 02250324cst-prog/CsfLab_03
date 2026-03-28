def check_even_odd(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(f"{i} -> Even")
        else:
            print(f"{i} -> Odd")
num = int(input("Enter n:"))
check_even_odd(num)