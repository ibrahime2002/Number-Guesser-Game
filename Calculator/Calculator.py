def add(num1, num2): return num1 + num2
def subtract(num1, num2): return num1 - num2
def multiply(num1, num2): return num1 * num2
def divide(num1, num2): return num1 / num2

def view(history):
    print("\n--- Calculation History ---")
    for item in history:
        print(item)
    print("----------------------------\n")

operand_list = ['+', '-', '*', '/']
use_result = "no"
result = 0
result_list = []

while True:
    # Exit or continue
    while True:
        exit_choice = input("\nDo you want to calculate or quit? (c = calculate / q = quit): ").lower().strip()
        if exit_choice in ['c', 'calculate']:
            break
        elif exit_choice in ['q', 'quit']:
            print("Thanks for using the calculator! Goodbye 👋")
            quit()
        else:
            print("Invalid choice! Please type 'c' to calculate or 'q' to quit.")

    if use_result == "no":
        expression = input("Enter an expression (e.g. 5+3): ").replace(" ", "")
    elif use_result == "yes":
        expression = input(f"Previous result: {result}\nEnter operator and number (e.g. *4): ").replace(" ", "")
        expression = str(result) + expression  # Combine with previous result

    # Find operator
    found = False
    for op in operand_list:
        if op in expression:
            index = expression.find(op)
            operand = op
            found = True
            break
    if not found:
        print(f"Wrong operand! Please use one of {operand_list}")
        continue

    try:
        n1 = float(expression[:index])
        n2 = float(expression[index+1:])
    except ValueError:
        print("Invalid numbers. Try again.")
        continue

    if operand == '/' and n2 == 0:
        print("Cannot divide by zero.")
        continue

    # Perform calculation
    if operand == '+':
        result = add(n1, n2)
    elif operand == '-':
        result = subtract(n1, n2)
    elif operand == '*':
        result = multiply(n1, n2)
    elif operand == '/':
        result = divide(n1, n2)

    result_str = f"{n1} {operand} {n2} = {result}"
    print("Result:", result_str)
    result_list.append(result_str)

    # Ask to see history
    while True:
        print_history = input("See history? (y = yes / n = no): ").lower().strip()
        if print_history in ['y', 'yes']:
            view(result_list)
            break
        elif print_history in ['n', 'no']:
            break
        else:
            print("Invalid choice! Please type 'y' or 'n'.")

    # Ask if result should be reused
    while True:
        use_result = input("Use this result in next calculation? (yes / no): ").lower().strip()
        if use_result in ['yes', 'no']:
            break
        else:
            print("Invalid choice! Please type 'yes' or 'no'.")
