def show_main_menu():
    print("\n==========================================")
    print("  EMPLOYEE LEAVE & ATTENDANCE PORTAL")
    print("==========================================")
    print("1. Employee Menu")
    print("2. Manager Menu")
    print("3. Exit")
    print("------------------------------------------")

def employee_menu():
    while True:
        print("\n--- EMPLOYEE MENU ---")
        print("1. Check Leave Balance")
        print("2. Apply for Leave")
        print("3. Mark / View Attendance")
        print("4. Back to Main Menu")
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            print("[Info] Check Leave Balance feature coming soon...")
        elif choice == "2":
            print("[Info] Apply for Leave feature coming soon...")
        elif choice == "3":
            print("[Info] Attendance feature coming soon...")
        elif choice == "4":
            break
        else:
            print("[Error] Invalid choice. Please enter 1 to 4.")

def manager_menu():
    while True:
        print("\n--- MANAGER MENU ---")
        print("1. Add New Employee")
        print("2. View Pending Leave Requests")
        print("3. Approve / Reject Leave Request")
        print("4. View Attendance Summary & Audit Log")
        print("5. Back to Main Menu")
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            print("[Info] Add Employee feature coming soon...")
        elif choice == "2":
            print("[Info] Pending Requests feature coming soon...")
        elif choice == "3":
            print("[Info] Approve/Reject feature coming soon...")
        elif choice == "4":
            print("[Info] Summary & Audit Log feature coming soon...")
        elif choice == "5":
            break
        else:
            print("[Error] Invalid choice. Please enter 1 to 5.")

def main():
    while True:
        show_main_menu()
        choice = input("Select your role (1-3): ").strip()

        if choice == "1":
            employee_menu()
        elif choice == "2":
            manager_menu()
        elif choice == "3":
            print("Exiting portal. Goodbye!")
            break
        else:
            print("[Error] Invalid selection. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
