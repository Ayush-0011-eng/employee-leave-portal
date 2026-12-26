# Temporary in-memory storage (will connect to SQLite repository later)
employees = {}


def show_main_menu():
    print("\n==========================================")
    print("  EMPLOYEE LEAVE & ATTENDANCE PORTAL")
    print("==========================================")
    print("1. Employee Menu")
    print("2. Manager Menu")
    print("3. Exit")
    print("------------------------------------------")


def add_employee_flow():
    print("\n--- ADD NEW EMPLOYEE ---")
    emp_id = input("Enter Employee ID (e.g., E101): ").strip().upper()
    if not emp_id:
        print("[Error] Employee ID cannot be blank.")
        return

    if emp_id in employees:
        print(f"[Error] Employee ID '{emp_id}' already exists.")
        return

    name = input("Enter Employee Name (e.g., Asha): ").strip()
    if not name:
        print("[Error] Employee name cannot be blank.")
        return

    balance_str = input("Enter Initial Leave Balance (e.g., 5): ").strip()
    try:
        balance = int(balance_str)
        if balance < 0:
            print("[Error] Leave balance cannot be negative.")
            return
    except ValueError:
        print("[Error] Invalid number. Please enter a whole number for leave balance.")
        return

    employees[emp_id] = {"name": name, "leave_balance": balance}
    print(f"[Success] Employee '{name}' ({emp_id}) added with {balance} leave days.")


def check_balance_flow():
    print("\n--- CHECK LEAVE BALANCE ---")
    emp_id = input("Enter Employee ID: ").strip().upper()
    if not emp_id:
        print("[Error] Employee ID cannot be blank.")
        return

    emp = employees.get(emp_id)
    if not emp:
        print(f"[Error] Employee ID '{emp_id}' not found.")
        return

    print(f"Employee: {emp['name']} ({emp_id}) | Remaining Leave Balance: {emp['leave_balance']} days")


def employee_menu():
    while True:
        print("\n--- EMPLOYEE MENU ---")
        print("1. Check Leave Balance")
        print("2. Apply for Leave")
        print("3. Mark / View Attendance")
        print("4. Back to Main Menu")
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            check_balance_flow()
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
            add_employee_flow()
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
