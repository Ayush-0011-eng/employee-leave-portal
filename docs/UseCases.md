# Project 08: Employee Leave and Attendance Portal
## Day 3: End-to-End Use Case & MVP Scope (Student 1)

### 1. Primary End-to-End Use Case
**Workflow:** Employee Request → Manager Decision → Balance Update → Summary

* **Actors:** Employee (e.g., Asha - `E101`), Manager
* **Precondition:** Employee `E101` exists in the SQLite database with an initial leave balance of `5` days.

#### A. Main Success Scenario (Valid Flow):
1. **Employee Action:** Asha (`E101`) starts the CLI, selects the **Employee** role, and chooses "Apply for Leave".
2. **Input:** Asha enters her Employee ID (`E101`) and requests `2` days of leave.
3. **System Response:** The system validates `E101`, creates Leave Request `L101` with status `Pending`, and keeps her leave balance at `5` days.
4. **Manager Action:** The Manager opens the CLI, selects the **Manager** role, and views pending requests.
5. **Approval:** The Manager selects request `L101` and chooses "Approve".
6. **Validation & Update:** The system verifies that requested days (`2`) ≤ available balance (`5`). It changes `L101` status to `Approved` and updates Asha's remaining balance to `3` days.
7. **Summary & Audit Log:** Both Employee and Manager can now view the updated balance (`3 days`), attendance/leave summary, and the recorded action in the Audit Log.

#### B. Alternative / Invalid Flow (Business Rule Violation):
1. Employee `E101` (available balance `5` days) submits a request for `6` days of leave.
2. When the Manager attempts to approve the `6-day` request, the system blocks the approval because `6 > 5`.
3. The system displays a clear rejection message ("Insufficient leave balance") and leaves all saved database records unchanged.

---

### 2. Approved MVP Scope (In-Scope Features)
* **Employee Management:** Add and search employee records (`employee_id`, `name`, `leave_balance`).
* **Leave Application:** Submit leave requests (`Pending` state).
* **Leave Approval/Rejection:** Approve or reject requests while strictly enforcing the balance rule.
* **Balance Calculation:** Automatically deduct approved leave days from the employee's balance.
* **Attendance & Summary:** Record attendance and view employee/team summaries.
* **Audit Log:** Track all key actions (employee creation, leave application, approval/rejection).
* **Data Safety:** SQLite persistence across restarts and database backup/restore scripts.
