import repository as repo

def show_main_menu():
    print("\n==========================================")
    print("  EMPLOYEE LEAVE & ATTENDANCE PORTAL (SQLite)")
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

    ok, msg = repo.add_employee(emp_id, name, balance)
    print(f"[{'Success' if ok else 'Error'}] {msg}")

def check_balance_flow():
    print("\n--- CHECK LEAVE BALANCE ---")
    emp_id = input("Enter Employee ID: ").strip().upper()
    if not emp_id:
        print("[Error] Employee ID cannot be blank.")
        return

    emp = repo.get_employee(emp_id)
    if not emp:
        print(f"[Error] Employee ID '{emp_id}' not found.")
        return

    print(f"Employee: {emp['name']} ({emp_id}) | Remaining Leave Balance: {emp['leave_balance']} days")

def apply_leave_flow():
    print("\n--- APPLY FOR LEAVE ---")
    emp_id = input("Enter Employee ID: ").strip().upper()
    days_str = input("Enter number of leave days: ").strip()
    try:
        days = int(days_str)
        if days <= 0:
            print("[Error] Leave days must be greater than zero.")
            return
    except ValueError:
        print("[Error] Invalid number. Please enter a valid number of days.")
        return

    ok, msg = repo.apply_leave(emp_id, days)
    print(f"[{'Success' if ok else 'Error'}] {msg}")

def attendance_flow():
    print("\n--- MARK / VIEW ATTENDANCE ---")
    emp_id = input("Enter Employee ID: ").strip().upper()
    if not repo.get_employee(emp_id):
        print(f"[Error] Employee ID '{emp_id}' not found.")
        return

    print("1. Mark Today's Attendance")
    print("2. View Attendance Summary")
    sub_choice = input("Choose option (1-2): ").strip()

    if sub_choice == "1":
        status = input("Enter status (P for Present / A for Absent): ").strip().upper()
        if status not in ("P", "A"):
            print("[Error] Invalid status. Enter 'P' or 'A'.")
            return
        ok, msg = repo.mark_attendance(emp_id, status)
        print(f"[{'Success' if ok else 'Error'}] {msg}")
    elif sub_choice == "2":
        rec = repo.get_attendance_summary(emp_id)
        total = rec["Present"] + rec["Absent"]
        print(f"\nAttendance Summary for {rec['name']} ({emp_id}):")
        print(f"Total Recorded Days: {total} | Present: {rec['Present']} | Absent: {rec['Absent']}")
    else:
        print("[Error] Invalid option. Choose 1 or 2.")

def view_pending_leaves_flow():
    print("\n--- PENDING LEAVE REQUESTS ---")
    pending = repo.get_pending_leaves()
    if not pending:
        print("No pending leave requests found.")
        return

    for req in pending:
        print(f"Request ID: {req['request_id']} | Employee: {req['name']} ({req['employee_id']}) | Days Requested: {req['days']} | Available Balance: {req['leave_balance']}")

def decide_leave_flow():
    print("\n--- APPROVE / REJECT LEAVE REQUEST ---")
    req_id = input("Enter Leave Request ID (e.g., L101): ").strip().upper()
    decision = input("Enter decision (A for Approve / R for Reject): ").strip().upper()
    ok, msg = repo.decide_leave(req_id, decision)
    print(f"[{'Success' if ok else 'Error'}] {msg}")

def view_reports_and_logs_flow():
    print("\n--- ATTENDANCE SUMMARY & AUDIT LOG ---")
    print("1. Team Attendance Summary")
    print("2. System Audit Log")
    sub_choice = input("Choose option (1-2): ").strip()

    if sub_choice == "1":
        summary = repo.get_attendance_summary()
        if not summary:
            print("No employees registered yet.")
            return
        for rec in summary:
            print(f"{rec['name']} ({rec['emp_id']}) -> Present: {rec['Present']} | Absent: {rec['Absent']} | Leave Balance: {rec['leave_balance']}")
    elif sub_choice == "2":
        logs = repo.get_audit_logs()
        if not logs:
            print("Audit log is currently empty.")
            return
        print("\n--- SYSTEM AUDIT LOG ---")
        for entry in logs:
            print(f"[{entry['timestamp']}] {entry['action']}")
    else:
        print("[Error] Invalid option. Choose 1 or 2.")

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
            apply_leave_flow()
        elif choice == "3":
            attendance_flow()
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
            view_pending_leaves_flow()
        elif choice == "3":
            decide_leave_flow()
        elif choice == "4":
            view_reports_and_logs_flow()
        elif choice == "5":
            break
        else:
            print("[Error] Invalid choice. Please enter 1 to 5.")

def main():
    repo.init_db()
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
