# User Guide: Employee Leave and Attendance Portal
## Student 1 (CLI & User Experience)

### 1. How to Start the Application
Open PowerShell or Terminal inside the project folder and run:
```powershell
python src\main.py
```

### 2. Main Menu Roles
When the portal starts, select your role:
* **1. Employee Menu:** For applying leave, checking balance, and marking attendance.
* **2. Manager Menu:** For adding employees, approving/rejecting leave requests, and viewing reports/logs.
* **3. Exit:** Safely closes the portal.

---

### 3. Manager Step-by-Step Guide
1. **Add New Employee (Option 1):**
   * Enter a unique Employee ID (e.g., `E101`), Name (e.g., `Asha`), and Initial Leave Balance (e.g., `5`).
   * *Note:* Blank IDs, duplicate IDs, or negative balances are automatically rejected.
2. **View Pending Requests (Option 2):**
   * Displays all leave requests currently waiting for approval along with the employee's available balance.
3. **Approve / Reject Leave (Option 3):**
   * Enter the Leave Request ID (e.g., `L101`) and type `A` to Approve or `R` to Reject.
   * *Rule:* Approval is blocked if requested days exceed the employee's remaining balance.
4. **View Attendance Summary & Audit Log (Option 4):**
   * Choose `1` to see team-wide attendance and leave balances, or `2` to view the timestamped System Audit Log.

---

### 4. Employee Step-by-Step Guide
1. **Check Leave Balance (Option 1):** Enter your Employee ID (e.g., `E101`) to see remaining leave days.
2. **Apply for Leave (Option 2):** Enter your Employee ID and requested days to generate a `Pending` request (e.g., `L101`).
3. **Mark / View Attendance (Option 3):** Choose `1` to mark today's status (`P` for Present, `A` for Absent) or `2` to view your attendance summary.
