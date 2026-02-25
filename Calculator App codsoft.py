import datetime

# -------- Colors --------
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RESET = "\033[0m"

history = []

def show_menu():
    avoid = ""
    print(YELLOW + """
🧮  SMART CALCULATOR
--------------------------------
1️⃣  Addition
2️⃣  Subtraction
3️⃣  Multiplication
4️⃣  Division
5️⃣  Power
6️⃣  Modulus
7️⃣  View History
8️⃣  Exit
--------------------------------
""" + RESET)

def calculate(choice, num1, num2):
    if choice == "1":
        return num1 + num2
    elif choice == "2":
        return num1 - num2
    elif choice == "3":
        return num1 * num2
    elif choice == "4":
        if num2 == 0:
            return "Error: Division by zero"
        return num1 / num2
    elif choice == "5":
        return num1 ** num2
    elif choice == "6":
        return num1 % num2

while True:
    show_menu()
    choice = input("👉 Choose operation: ")

    if choice == "8":
        print(GREEN + "👋 Thank you for using Smart Calculator!" + RESET)
        break

    elif choice == "7":
        print(BLUE + "\n📜 Calculation History:" + RESET)
        for record in history:
            print(record)
        continue

    if choice not in ["1","2","3","4","5","6"]:
        print(RED + "Invalid choice! Try again." + RESET)
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print(RED + "Invalid input! Please enter numbers only." + RESET)
        continue

    result = calculate(choice, num1, num2)

    print(GREEN + f"✅ Result: {result}" + RESET)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    history.append(f"{timestamp} | {num1} op {choice} {num2} = {result}")