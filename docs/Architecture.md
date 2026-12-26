# Project 08: Employee Leave and Attendance Portal
## Day 4: System Architecture & Layer Interfaces (Student 1)

### 1. Layered Architecture Flow
The application follows a clean 4-layer architecture to separate user interaction, business rules, and database storage:

```text
+-------------------------------------------------------+

|  1. Presentation Layer: CLI Menu (src/main.py)        |
|     - Role selection (Employee / Manager)             |
|     - Captures user prompts & displays formatted output|
+---------------------------+---------------------------+
                            | Calls service methods
                            v
+-------------------------------------------------------+

|  2. Service Layer: Business Logic (src/services.py)   |
|     - Validates leave balance (days <= balance)       |
|     - Handles approval/rejection & audit logging      |
+---------------------------+---------------------------+
                            | Uses domain objects & calls DB
                            v
+-------------------------------------------------------+

|  3. Domain & Repository Layer                         |
|     - src/models.py (Employee, LeaveRequest, etc.)    |
|     - src/repository.py (Parameterised SQLite CRUD)   |
+---------------------------+---------------------------+
                            | Executes SQL queries
                            v
+-------------------------------------------------------+

|  4. Storage Layer: SQLite Database (data/portal.db)   |
|     - Persistent tables for Employees, Leaves, Logs   |
+-------------------------------------------------------+
```

---

### 2. Agreed Module Responsibilities & Interfaces

#### A. `src/main.py` (Owner: Student 1)
* **Responsibility:** Displays role-based menus, reads keyboard input, handles basic empty-input checks, and catches errors cleanly without crashing.
* **Calls to Service:**
  * `add_employee(emp_id, name, leave_balance)`
  * `get_employee_balance(emp_id)`
  * `apply_leave(emp_id, days)`
  * `get_pending_leaves()`
  * `decide_leave(request_id, decision)`
  * `mark_attendance(emp_id, status)` / `get_attendance_summary(emp_id)`
  * `get_audit_logs()`

#### B. `src/models.py` (Owner: Student 2)
* **Classes:** `Employee`, `Attendance`, `LeaveRequest`, `LeavePolicy`
* **Validation:** Rejects blank IDs, invalid names, and negative leave balances on object creation.

#### C. `src/services.py` (Owner: Student 2 & 4)
* **Rule Enforcement:** Blocks leave approval if `requested_days > employee.leave_balance`.
* **Atomicity:** Ensures leave status update, balance deduction, and audit log entry happen together.

#### D. `src/repository.py` (Owner: Student 3)
* **Responsibility:** Manages SQLite connection (`data/portal.db`), table creation, and parameterised `INSERT`, `SELECT`, and `UPDATE` queries.
