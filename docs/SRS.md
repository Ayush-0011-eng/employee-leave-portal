# Project 08: Employee Leave and Attendance Portal
## Team Lead: Student 1

### 1. Problem Statement & Goal
* **Problem:** Managing employee attendance, leave requests, and leave balances manually causes calculation errors and delays.
* **Goal:** Build a Python Command-Line (CLI) and SQLite application using fictional data to track attendance, submit leave requests, and automatically update leave balances.

### 2. Target Users
* **Employee:** Checks leave balance, marks attendance, applies for leave.
* **Manager:** Adds employees, approves/rejects leaves, views reports & audit logs.

### 3. Functional Requirements (SRS v1)
* **FR-1:** Add and view employee records (`employee_id`, `name`, `leave_balance` e.g., `E101, Asha, 5`).
* **FR-2:** Role-aware menu (separate options for Employee and Manager).
* **FR-3:** Employee submits leave request (creates `Pending` request e.g., `L101`).
* **FR-4:** Manager approves/rejects leave. Approval is blocked if requested days > available balance.
* **FR-5:** Approving leave deducts days from balance; rejecting keeps balance unchanged.
* **FR-6:** Track daily attendance and show attendance summary.
* **FR-7:** Maintain an audit log of all actions.

### 4. 10 User Stories & Acceptance Criteria
1. **US-01 (Add Employee):** Manager adds `E101, Asha, 5`. Blank or duplicate IDs are rejected.
2. **US-02 (Select Role):** User chooses Employee or Manager role to see relevant menu options.
3. **US-03 (Check Balance):** Employee enters `E101` and sees `5 days`. Invalid ID `UNKNOWN-999` shows "Not found" without crashing.
4. **US-04 (Apply Leave):** `E101` requests `2` days -> creates `L101` (`Pending`), balance stays `5`.
5. **US-05 (View Requests):** Manager sees all `Pending` leave requests.
6. **US-06 (Approve Leave):** Manager approves `L101` -> status becomes `Approved`, remaining balance becomes `3`.
7. **US-07 (Block Extra Leave):** Approving `6` days when balance is `5` is rejected; database stays unchanged.
8. **US-08 (Reject Leave):** Manager rejects a request -> status becomes `Rejected`, balance stays unchanged.
9. **US-09 (Attendance Summary):** View count of present/absent days for an employee.
10. **US-10 (Audit Log):** Manager views log of created employees and leave approvals/rejections.
