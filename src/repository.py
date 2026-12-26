import os
import sqlite3
from datetime import datetime

DB_PATH = os.path.join("data", "portal.db")

def get_connection():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                leave_balance INTEGER NOT NULL CHECK(leave_balance >= 0)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS leave_requests (
                request_id TEXT PRIMARY KEY,
                employee_id TEXT NOT NULL,
                days INTEGER NOT NULL CHECK(days > 0),
                status TEXT NOT NULL,
                FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                employee_id TEXT NOT NULL,
                status TEXT NOT NULL,
                recorded_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)

def log_action(action_text):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_connection() as conn:
        conn.execute("INSERT INTO audit_logs (action, timestamp) VALUES (?, ?)", (action_text, ts))

def add_employee(emp_id, name, balance):
    with get_connection() as conn:
        cur = conn.execute("SELECT 1 FROM employees WHERE employee_id = ?", (emp_id,))
        if cur.fetchone():
            return False, f"Employee ID '{emp_id}' already exists."
        conn.execute(
            "INSERT INTO employees (employee_id, name, leave_balance) VALUES (?, ?, ?)",
            (emp_id, name, balance)
        )
    log_action(f"Manager added employee {name} ({emp_id}) with {balance} leave days.")
    return True, f"Employee '{name}' ({emp_id}) added with {balance} leave days."

def get_employee(emp_id):
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM employees WHERE employee_id = ?", (emp_id,))
        return cur.fetchone()

def apply_leave(emp_id, days):
    emp = get_employee(emp_id)
    if not emp:
        return False, f"Employee ID '{emp_id}' not found."
    with get_connection() as conn:
        cur = conn.execute("SELECT COUNT(*) FROM leave_requests")
        next_num = 101 + cur.fetchone()[0]
        req_id = f"L{next_num}"
        conn.execute(
            "INSERT INTO leave_requests (request_id, employee_id, days, status) VALUES (?, ?, ?, 'Pending')",
            (req_id, emp_id, days)
        )
    log_action(f"Employee {emp_id} applied for {days} days leave (Request ID: {req_id}).")
    return True, f"Leave request {req_id} submitted for {days} days (Status: Pending)."

def get_pending_leaves():
    with get_connection() as conn:
        cur = conn.execute("""
            SELECT lr.request_id, lr.employee_id, lr.days, e.name, e.leave_balance
            FROM leave_requests lr
            JOIN employees e ON lr.employee_id = e.employee_id
            WHERE lr.status = 'Pending'
        """)
        return cur.fetchall()

def decide_leave(req_id, decision):
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM leave_requests WHERE request_id = ?", (req_id,))
        req = cur.fetchone()
        if not req:
            return False, f"Leave Request ID '{req_id}' not found."
        if req["status"] != "Pending":
            return False, f"Request {req_id} is already {req['status']}."

        emp = conn.execute("SELECT * FROM employees WHERE employee_id = ?", (req["employee_id"],)).fetchone()
        if decision == "A":
            if req["days"] > emp["leave_balance"]:
                return False, f"Cannot approve! Requested ({req['days']} days) exceeds available balance ({emp['leave_balance']} days)."
            new_bal = emp["leave_balance"] - req["days"]
            conn.execute("UPDATE employees SET leave_balance = ? WHERE employee_id = ?", (new_bal, emp["employee_id"]))
            conn.execute("UPDATE leave_requests SET status = 'Approved' WHERE request_id = ?", (req_id,))
            msg = f"Request {req_id} Approved! {emp['name']}'s remaining balance is now {new_bal} days."
            log_msg = f"Manager APPROVED {req_id} ({req['days']} days) for {emp['employee_id']}. Remaining balance: {new_bal}."
        elif decision == "R":
            conn.execute("UPDATE leave_requests SET status = 'Rejected' WHERE request_id = ?", (req_id,))
            msg = f"Request {req_id} Rejected. {emp['name']}'s balance remains {emp['leave_balance']} days."
            log_msg = f"Manager REJECTED {req_id} for {emp['employee_id']}."
        else:
            return False, "Invalid choice. Enter 'A' to Approve or 'R' to Reject."
    log_action(log_msg)
    return True, msg

def mark_attendance(emp_id, status_code):
    emp = get_employee(emp_id)
    if not emp:
        return False, f"Employee ID '{emp_id}' not found."
    label = "Present" if status_code == "P" else "Absent"
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO attendance (employee_id, status, recorded_at) VALUES (?, ?, ?)",
            (emp_id, label, ts)
        )
    log_action(f"Attendance marked {label.upper()} for {emp['name']} ({emp_id}).")
    return True, f"Marked {label.upper()} for {emp['name']} ({emp_id})."

def get_attendance_summary(emp_id=None):
    with get_connection() as conn:
        if emp_id:
            emp = get_employee(emp_id)
            if not emp:
                return None
            p = conn.execute("SELECT COUNT(*) FROM attendance WHERE employee_id = ? AND status = 'Present'", (emp_id,)).fetchone()[0]
            a = conn.execute("SELECT COUNT(*) FROM attendance WHERE employee_id = ? AND status = 'Absent'", (emp_id,)).fetchone()[0]
            return {"name": emp["name"], "emp_id": emp_id, "Present": p, "Absent": a, "leave_balance": emp["leave_balance"]}
        else:
            emps = conn.execute("SELECT * FROM employees").fetchall()
            summary = []
            for e in emps:
                p = conn.execute("SELECT COUNT(*) FROM attendance WHERE employee_id = ? AND status = 'Present'", (e["employee_id"],)).fetchone()[0]
                a = conn.execute("SELECT COUNT(*) FROM attendance WHERE employee_id = ? AND status = 'Absent'", (e["employee_id"],)).fetchone()[0]
                summary.append({"name": e["name"], "emp_id": e["employee_id"], "Present": p, "Absent": a, "leave_balance": e["leave_balance"]})
            return summary

def get_audit_logs():
    with get_connection() as conn:
        return conn.execute("SELECT timestamp, action FROM audit_logs ORDER BY id ASC").fetchall()
