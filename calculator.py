while True:
    print("\n1. Add  2. Subtract  3. Multiply  4. Divide  5. Exit")
    choice = input("Enter your choice: ")

    if choice == '5':
        print("End")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == '1':
        print("Output:", a + b)
    elif choice == '2':
        print("Output:", a - b)
    elif choice == '3':
        print("Output:", a * b)
    elif choice == '4':
        print("Output:", "Error! Division by zero." if b == 0 else a / b)
    else:
        print("Invalid choice!")
