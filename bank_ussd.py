def banking_system():
    account = {
        "name": "Muhammad Aliyu Bukar",
        "account_number": "INF24U4211",
        "balance": 450,
        "passcode": "4211",
        "bank_code": "*4211#"
    }
    print("Welcome to KIDA & SONS Bank Mobile Service")
    code = input("Please dial your bank code (e.g. *4211#): ")
    if code != account["bank_code"]:
        print("Invalid bank code. Please try again.")
        return
    while True:
        print("\n--- KIDA & SONS Bank Menu ---")
        print("1. Balance")
        print("2. Transfer")
        print("3. Airtime")
        print("4. Data")
        print("5. Pay Bills")
        print("6. Add Money")
        print("7. Withdraw")
        print("8. Profile")
        print("0. Exit")
        choice = input("Select an option: ")
        # === 1. BALANCE ===
        if choice == "1":
            pin = input("Enter your 4-digit passcode: ")
            if pin == account["passcode"]:
                print(f"Your account balance is ₦{account['balance']}")
            else:
                print("ncorrect passcode.")
        # === 2. TRANSFER ===
        elif choice == "2":
            acc_no = input("Enter recipient account number: ")
            amount = float(input("Enter amount to transfer: ₦"))
            pin = input("Enter your passcode: ")
            if pin == account["passcode"]:
                if amount <= account["balance"]:
                    account["balance"] -= amount
                    print(f"Transfer of ₦{amount} to {acc_no} successful.")
                    print(f"New balance: ₦{account['balance']}")
                else:
                    print("Insufficient balance.")
            else:
                print("Incorrect passcode.")
        # === 3. AIRTIME ===
        elif choice == "3":
            print("1. Self")
            print("2. Others")
            sub = input("Select option: ")
            if sub == "1":
                amount = float(input("Enter amount for airtime: ₦"))
                pin = input("Enter passcode: ")
                if pin == account["passcode"]:
                    if amount <= account["balance"]:
                        account["balance"] -= amount
                        print(f"Airtime of ₦{amount} successfully recharged to your line.")
                    else:
                        print("Insufficient balance.")
                else:
                    print("Incorrect passcode.")
            elif sub == "2":
                phone = input("Enter recipient phone number: ")
                amount = float(input("Enter amount: ₦"))
                pin = input("Enter passcode: ")
                if pin == account["passcode"]:
                    if amount <= account["balance"]:
                        account["balance"] -= amount
                        print(f"Airtime of ₦{amount} sent to {phone}.")
                    else:
                        print("Insufficient balance.")
                else:
                    print("Incorrect passcode.")
        # === 4. DATA ===
        elif choice == "4":
            print("1. Self")
            print("2. Others")
            sub = input("Select option: ")
            if sub == "1":
                plan = input("Enter data plan (e.g. 1GB, 2GB): ")
                print(f"You have successfully purchased {plan} for your line.")
            elif sub == "2":
                phone = input("Enter recipient phone number: ")
                plan = input("Enter data plan (e.g. 1GB, 2GB): ")
                print(f"You have successfully purchased {plan} for {phone}.")
        # === 5. PAY BILLS ===
        elif choice == "5":
            company_id = input("Enter company ID: ")
            amount = float(input("Enter bill amount: ₦"))
            pin = input("Enter your passcode: ")
            if pin == account["passcode"]:
                if amount <= account["balance"]:
                    account["balance"] -= amount
                    print(f"Bill of ₦{amount} paid successfully to company {company_id}.")
                else:
                    print("Insufficient balance.")
            else:
                print("Incorrect passcode.")
        # === 6. ADD MONEY ===
        elif choice == "6":
            print("1. Deposit")
            print("2. Cash")
            mode = input("Select mode of deposit: ")
            amount = float(input("Enter amount to add: ₦"))
            account["balance"] += amount
            print(f"₦{amount} successfully added to your account.")
            print(f"New balance: ₦{account['balance']}")
        # === 7. WITHDRAW ===
        elif choice == "7":
            print("1. ATM")
            print("2. Cheque")
            print("3. Transfer")
            mode = input("Select withdrawal mode: ")
            amount = float(input("Enter amount to withdraw: ₦"))
            pin = input("Enter passcode: ")
            if pin == account["passcode"]:
                if amount <= account["balance"]:
                    account["balance"] -= amount
                    print(f"Withdrawal of ₦{amount} successful via {mode}.")
                else:
                    print("Insufficient balance.")
            else:
                print("Incorrect passcode.")
        # === 8. PROFILE ===
        elif choice == "8":
            print("\n--- Account Profile ---")
            print(f"Name: {account['name']}")
            print(f"Account Number: {account['account_number']}")
            print(f"Balance: ₦{account['balance']}")
            print("------------------------")
        # === EXIT ===
        elif choice == "0":
            print("Thank you for using KIDA AND SONS Bank Mobile Service. Goodbye!")
            break
        else:
            print("Invalid option. Please select again.")
banking_system()