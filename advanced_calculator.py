import math

def advanced_calculator(): print(“===== Advanced Calculator =====”)
print(“Operations:”) print(“1. Addition (+)”) print(“2. Subtraction
(-)”) print(“3. Multiplication (*)“) print(”4. Division (/)“) print(”5.
Power (a^b)“) print(”6. Square Root (√)“) print(”7. Logarithm (log)“)
print(”8. Trigonometry (sin, cos, tan)“) print(”9. Factorial”) print(“0.
Exit”)

    while True:
        choice = input("\nChoose an operation (0-9): ")

        if choice == "0":
            print("Exiting Calculator. Goodbye!")
            break

        elif choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", a + b)

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", a - b)

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", a * b)

        elif choice == "4":
            a = float(input("Enter numerator: "))
            b = float(input("Enter denominator: "))
            if b == 0:
                print("Error: Cannot divide by zero!")
            else:
                print("Result:", a / b)

        elif choice == "5":
            a = float(input("Enter base: "))
            b = float(input("Enter exponent: "))
            print("Result:", math.pow(a, b))

        elif choice == "6":
            a = float(input("Enter a number: "))
            if a < 0:
                print("Error: Negative number has no real square root!")
            else:
                print("Result:", math.sqrt(a))

        elif choice == "7":
            a = float(input("Enter a number: "))
            if a <= 0:
                print("Error: Log undefined for zero or negative number!")
            else:
                print("Result:", math.log(a))

        elif choice == "8":
            angle = float(input("Enter angle in degrees: "))
            radian = math.radians(angle)
            print("sin:", math.sin(radian))
            print("cos:", math.cos(radian))
            print("tan:", math.tan(radian))

        elif choice == "9":
            n = int(input("Enter a number: "))
            if n < 0:
                print("Error: Factorial not defined for negative numbers!")
            else:
                print("Result:", math.factorial(n))

        else:
            print("Invalid choice! Try again.")

advanced_calculator()
