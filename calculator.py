# Continuous Python Calculator
# Author: Ntshuxekani

print("Welcome to Ntshuxekani's Calculator!")
print("Type 'exit' at any time to quit.\n")

while True:
    # Get first number or exit
    num1 = input("Enter the first number: ")
    if num1.lower() == 'exit':
        print("\nGoodbye! 👋 Thank you for using the calculator.")
        break

    # Validate first number
    try:
        num1 = float(num1)
    except ValueError:
        print("❌ Invalid input! Please enter a valid number.\n")
        continue

    # Get second number or exit
    num2 = input("Enter the second number: ")
    if num2.lower() == 'exit':
        print("\nGoodbye! 👋 Thank you for using the calculator.")
        break

    # Validate second number
    try:
        num2 = float(num2)
    except ValueError:
        print("❌ Invalid input! Please enter a valid number.\n")
        continue

    # Show available operations
    print("\nSelect operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    # Get user choice or exit
    choice = input("\nEnter your choice (1/2/3/4): ")
    if choice.lower() == 'exit':
        print("\nGoodbye! 👋 Thank you for using the calculator.")
        break

    # Perform the operation
    result = None
    if choice == '1':
        result = num1 + num2
    elif choice == '2':
        result = num1 - num2
    elif choice == '3':
        result = num1 * num2
    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
        else:
            print("\n❌ Error! Division by zero is not allowed.\n")
            continue
    else:
        print("\n⚠️ Invalid choice! Please select 1, 2, 3, or 4.\n")
        continue

    # Format the result (remove decimals if not needed)
    if result.is_integer():
        result = int(result)

    print(f"\n✅ The result is: {result}\n")
    print("--------------------------------------")
