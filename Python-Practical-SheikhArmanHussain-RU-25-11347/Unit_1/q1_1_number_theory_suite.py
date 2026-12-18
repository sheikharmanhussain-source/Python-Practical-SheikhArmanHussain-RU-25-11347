import math

def prime_check_and_factors(n):
    if n < 2:
        print(f"{n} is not a prime number.")
        return
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    print(f"{n} is prime." if is_prime else f"{n} is not prime.")
    factors = []
    temp = n
    d = 2
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    print("Prime factors:", factors)

def armstrong_and_palindrome(n):
    s = str(abs(n))
    power = len(s)
    arm_sum = sum(int(d) ** power for d in s)
    print(f"{n} is Armstrong." if arm_sum == abs(n) else f"{n} is not Armstrong.")
    print(f"{n} is Palindrome." if s == s[::-1] else f"{n} is not Palindrome.")

def gcd_and_lcm(a, b):
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = abs(a * b) // gcd if gcd != 0 else 0
    print(f"GCD: {gcd}, LCM: {lcm}")

def numeric_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end="")
        for j in range(i - 1, 0, -1):
            print(j, end="")
        print()

while True:
    print("\n--- Number Theory & Pattern Suite ---")
    print("1. Prime Check & Prime Factors")
    print("2. Armstrong & Palindrome Check")
    print("3. GCD & LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Feature (Placeholder)")
    print("6. Exit")

    choice = input("Enter choice (1-6): ").strip()

    if choice == "6":
        print("Exiting program.")
        break
    elif choice == "5":
        pass
        print("Feature coming soon.")
        continue
    elif choice not in {"1", "2", "3", "4"}:
        print("Invalid choice. Please try again.")
        continue

    try:
        if choice == "1":
            num = int(input("Enter an integer: "))
            prime_check_and_factors(num)
        elif choice == "2":
            num = int(input("Enter an integer: "))
            armstrong_and_palindrome(num)
        elif choice == "3":
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            gcd_and_lcm(a, b)
        elif choice == "4":
            rows = int(input("Enter number of rows: "))
            numeric_pyramid(rows)
    except ValueError:
        print("Invalid numeric input. Try again.")
