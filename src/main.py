# Temporary in-memory storage (will connect to SQLite repository later)
employees = {}
leave_requests = {}
request_counter = 101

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

def apply_leave_flow():
    global request_counter
    print("\n--- APPLY FOR LEAVE ---")
    emp_id = input("Enter Employee ID: ").strip().upper()
    if emp_id not in employees:
        print(f"[Error] Employee ID '{emp_id}' not found.")
        return

    days_str = input("Enter number of leave days: ").strip()
    try:
        days = int(days_str)
        if days <= 0:
            print("[Error] Leave days must be greater than zero.")
            return
    except ValueError:
        print("[Error] Invalid number. Please enter a valid number of days.")
        return

    req_id = f"L{request_counter}"
    request_counter += 1
    leave_requests[req_id] = {
        "emp_id": emp_id,
        "days": days,
        "status": "Pending"
    }
    print(f"[Success] Leave request {req_id} submitted for {days} days (Status: Pending).")

def view_pending_leaves_flow():
    print("\n--- PENDING LEAVE REQUESTS ---")
    pending = [ (rid, req) for rid, req in leave_requests.items() if req["status"] == "Pending" ]
    if not pending:
        print("No pending leave requests found.")
        return

    for rid, req in pending:
        emp_name = employees[req["emp_id"]]["name"]
        bal = employees[req["emp_id"]]["leave_balance"]
        print(f"Request ID: {rid} | Employee: {emp_name} ({req['emp_id']}) | Days Requested: {req['days']} | Available Balance: {bal}")

def decide_leave_flow():
    print("\n--- APPROVE / REJECT LEAVE REQUEST ---")
    req_id = input("Enter Leave Request ID (e.g., L101): ").strip().upper()
    req = leave_requests.get(req_id)

    if not req:
        print(f"[Error] Leave Request ID '{req_id}' not found.")
        return

    if req["status"] != "Pending":
        print(f"[Error] Request {req_id} is already {req['status']}.")
        return

    decision = input("Enter decision (A for Approve / R for Reject): ").strip().upper()
    emp = employees[req["emp_id"]]

    if decision == "A":
        if req["days"] > emp["leave_balance"]:
            print(f"[Error] Cannot approve! Requested ({req['days']} days) exceeds available balance ({emp['leave_balance']} days).")
            return
        emp["leave_balance"] -= req["days"]
        req["status"] = "Approved"
        print(f"[Success] Request {req_id} Approved! {emp['name']}'s remaining balance is now {emp['leave_balance']} days.")
    elif decision == "R":
        req["status"] = "Rejected"
        print(f"[Success] Request {req_id} Rejected. {emp['name']}'s balance remains {emp['leave_balance']} days.")
    else:
        print("[Error] Invalid choice. Enter 'A' to Approve or 'R' to Reject.")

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
            print("[Info] Attendance feature coming in Day 8...")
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
            print("[Info] Summary & Audit Log coming in Day 8...")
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
