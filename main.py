import functions


def get_valid_amount(prompt_text):
    while True:
        user_input = input(prompt_text).strip().replace(",", "")
        try:
            amount = float(user_input)
            if amount < 0:
                print("Error: Amount cannot be negative. Try again.")
            else:
                return amount
        except ValueError:
            print("Invalid input! Please enter numbers only (e.g., 40000).")


def tax_menu(current_user):
    while True:
        print(f"\n=== Tax Calculator Menu (User: {current_user}) ===")
        print("1. Calculate Personal Income Tax")
        print("2. Run & Save 5 Test Cases (T01 - T05)")
        print("3. View All Saved Tax Records")
        print("4. Logout")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            print("\n--- Enter Income and Tax Relief (YA 2026) ---")
            income = get_valid_amount("Enter Annual Income (RM): ")
            relief = get_valid_amount("Enter Total Tax Relief (RM): ")

            result = functions.calculate_tax(current_user, income, relief)

            print("\n--- Tax Calculation Result ---")
            print(f"Annual Income     : RM {result['Annual Income']:.2f}")
            print(f"Total Tax Relief  : RM {result['Total Tax Relief']:.2f}")
            print(f"Chargeable Income : RM {result['Chargeable Income']:.2f}")
            print(f"Tax Before Rebate : RM {result['Tax Before Rebate']:.2f}")
            print(f"Tax Rebate        : RM {result['Tax Rebate']:.2f}")
            print(f"Final Tax Payable : RM {result['Final Tax Payable']:.2f}")

            save = input("\nSave this record to CSV? (y/n): ").strip().lower()
            if save == "y":
                functions.save_records([result])

        elif choice == "2":
            functions.run_test_cases(current_user)

        elif choice == "3":
            functions.view_records(user_id=current_user, show_all=True)

        elif choice == "4":
            print("Logged out successfully.")
            break

        else:
            print("Invalid choice! Please select 1 to 4 .")


def main():
    print("==============================================")
    print("  Malaysian Personal Income Tax Program 2026  ")
    print("==============================================")

    while True:
        print("\n--- Main Menu ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            user_id = input("Enter new User ID: ")
            ic_number = input("Enter 12-digit IC Number: ")
            success, message = functions.register_user(user_id, ic_number)
            print(message)

        elif choice == "2":
            user_id = input("Enter User ID: ")
            password = input("Enter Password (last 4 digits of IC): ")
            success, message = functions.login_user(user_id, password)
            print(message)

            if success:
                tax_menu(user_id.strip())

        elif choice == "3":
            print("Program ended. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")

main()
