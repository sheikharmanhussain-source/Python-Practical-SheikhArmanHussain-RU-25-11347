import math

class NegativeSqrtError(Exception):
    pass

history = []

def log_calc(expr, result):
    history.append({"expression": expr, "result": result})

while True:
    print("\n--- Scientific Calculator ---")
    print("1. Add  2. Sub  3. Mul  4. Div  5. Pow  6. Sqrt  7. Log  8. Sin  9. Cos  10. History  11. Exit")
    choice = input("Choose operation: ").strip()

    if choice == "11":
        break
    if choice == "10":
        for entry in history:
            print(f"{entry['expression']} = {entry['result']}")
        continue

    status = "FAILED"
    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == "1":
                res, expr = a + b, f"{a} + {b}"
            elif choice == "2":
                res, expr = a - b, f"{a} - {b}"
            elif choice == "3":
                res, expr = a * b, f"{a} * {b}"
            elif choice == "4":
                res, expr = a / b, f"{a} / {b}"
            elif choice == "5":
                res, expr = math.pow(a, b), f"{a} ^ {b}"
        elif choice == "6":
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Cannot take square root of a negative number.")
            res, expr = math.sqrt(a), f"sqrt({a})"
        elif choice == "7":
            a = float(input("Enter positive number: "))
            res, expr = math.log(a), f"ln({a})"
        elif choice == "8":
            deg = float(input("Enter angle in degrees: "))
            res, expr = math.sin(math.radians(deg)), f"sin({deg})"
        elif choice == "9":
            deg = float(input("Enter angle in degrees: "))
            res, expr = math.cos(math.radians(deg)), f"cos({deg})"
        else:
            print("Invalid option.")
            continue
    except ValueError as e:
        print("ValueError:", e)
    except ZeroDivisionError:
        print("ZeroDivisionError: Division by zero is not allowed.")
    except OverflowError:
        print("OverflowError: Result is too large.")
    except NegativeSqrtError as e:
        print("NegativeSqrtError:", e)
    else:
        print(f"Result: {res}")
        log_calc(expr, res)
        status = "SUCCESS"
    finally:
        print(f"[Audit Status]: {status}")
