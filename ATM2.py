# 🔹 Load users from file
users = {}

try:
    with open("data.txt", "r") as f:
        for line in f:
            name, pin, bal = line.strip().split(",")
            users[name] = [int(pin), int(bal)]
except:
    pass


# 🔹 Main menu (Login or Create Account)
print("1. Login")
print("2. Create Account")

main_choice = input("Enter choice: ")


# 🔹 Create new account
if main_choice == "2":
    username = input("Enter new username: ")

    if username in users:
        print("Username already exists!")
    else:
        pin = int(input("Enter new PIN: "))
        users[username] = [pin, 0]

        with open("data.txt", "w") as f:
            for name in users:
                f.write(f"{name},{users[name][0]},{users[name][1]}\n")

        print("Account created successfully!")


# 🔹 Login
elif main_choice == "1":
    username = input("Enter username: ")
    entered_pin = int(input("Enter PIN: "))

    if username in users and users[username][0] == entered_pin:
        print("Login successful")
        balance = users[username][1]

        # 🔹 ATM menu loop
        while True:
            print("\n1. Check Balance")
            print("2. Withdraw")
            print("3. Deposit")
            print("4. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                print("Your balance is:", balance)

            elif choice == "2":
                amount = int(input("Enter amount: "))
                if amount <= balance:
                    balance -= amount
                    print("Withdraw successful")

                    users[username][1] = balance

                    with open("data.txt", "w") as f:
                        for name in users:
                            f.write(f"{name},{users[name][0]},{users[name][1]}\n")
                else:
                    print("Insufficient balance")

            elif choice == "3":
                amount = int(input("Enter amount: "))
                balance += amount
                print("Deposit successful")

                users[username][1] = balance

                with open("data.txt", "w") as f:
                    for name in users:
                        f.write(f"{name},{users[name][0]},{users[name][1]}\n")

            elif choice == "4":
                print("Thank you. Goodbye!")
                break

            else:
                print("Invalid choice")

    else:
        print("Invalid username or PIN")


else:
    print("Invalid option")