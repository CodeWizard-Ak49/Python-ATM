class Atm:

    def __init__(self):
        self.pin = ""
        self.balance = 0
        self.menu()

    # ---------------- MENU ----------------
    def menu(self):

        print("\n" + "=" * 45)
        print("           WELCOME TO ATM")
        print("=" * 45)

        print("""
        1. Create PIN
        2. Change PIN
        3. Check Balance
        4. Withdraw Money
        5. Exit
        """)

        user_input = input("Enter your choice : ")

        if user_input == "1":
            self.create_pin()

        elif user_input == "2":
            self.change_pin()

        elif user_input == "3":
            self.check_balance()

        elif user_input == "4":
            self.withdraw()

        else:
            print("\nThank You For Using ATM")
            exit()

    # ---------------- CREATE PIN ----------------
    def create_pin(self):

        print("\n" + "=" * 45)
        print("              CREATE PIN")
        print("=" * 45)

        user_pin = input("Enter New PIN : ")
        self.pin = user_pin

        user_balance = int(input("Enter Initial Balance : ₹"))
        self.balance = user_balance

        print("\nPIN Created Successfully")
        print("Account Activated Successfully")

        self.menu()

    # ---------------- CHANGE PIN ----------------
    def change_pin(self):

        print("\n" + "=" * 45)
        print("              CHANGE PIN")
        print("=" * 45)

        old_pin = input("Enter Old PIN : ")

        if old_pin == self.pin:

            new_pin = input("Enter New PIN : ")
            self.pin = new_pin

            print("\nPIN Changed Successfully")

        else:
            print("\nIncorrect Old PIN")

        self.menu()

    # ---------------- CHECK BALANCE ----------------
    def check_balance(self):

        print("\n" + "=" * 45)
        print("            CHECK BALANCE")
        print("=" * 45)

        user_pin = input("Enter Your PIN : ")

        if user_pin == self.pin:

            print(f"\nAvailable Balance : ₹{self.balance}")

        else:
            print("\nIncorrect PIN")

        self.menu()

    # ---------------- WITHDRAW MONEY ----------------
    def withdraw(self):

        print("\n" + "=" * 45)
        print("            CASH WITHDRAWAL")
        print("=" * 45)

        user_pin = input("Enter Your PIN : ")

        if user_pin == self.pin:

            amount = int(input("Enter Amount : ₹"))

            if amount <= self.balance:

                self.balance -= amount

                print("\nWithdrawal Successful")
                print(f"Remaining Balance : ₹{self.balance}")

            else:
                print("\nInsufficient Balance")

        else:
            print("\nIncorrect PIN")

        self.menu()


# ---------------- OBJECT CREATION ----------------
obj1 = Atm()