# Final Evaluation Demo Script (5-Minute Live Walkthrough)
## Presenter: Student 1 (Team Lead)

### Step 1: Project Introduction (1 Minute)
* Explain the problem: Manual attendance and leave tracking cause errors and delays.
* Show the 4-layer architecture (`Menu -> Service -> Repository -> SQLite`) and GitHub repository history.

### Step 2: Manager Setup & Validation Check (1 Minute)
1. Run `python src\main.py` and select **2 (Manager Menu)**.
2. Select **1 (Add New Employee)** and enter: `E101`, `Asha`, `5`.
3. Show error handling: Try adding `E101` again or entering `-2` days to show the system rejects invalid inputs cleanly.

### Step 3: Employee Leave Request & Attendance (1 Minute)
1. Return to Main Menu (`5`) and select **1 (Employee Menu)**.
2. Select **3 (Mark/View Attendance)** -> Mark `E101` as `P` (Present).
3. Select **2 (Apply for Leave)** -> Apply `2` days for `E101` (Generates `L101` as `Pending`).
4. Select **1 (Check Leave Balance)** -> Show balance is still `5 days` until approved.

### Step 4: Manager Approval & Rule Enforcement (1.5 Minutes)
1. Switch to **2 (Manager Menu)** -> Select **2 (View Pending Leave Requests)** to show `L101`.
2. Select **3 (Approve / Reject Leave Request)** -> Enter `L101` and `A` (Approve).
3. Highlight the automatic balance update (`5 -> 3 days`).
4. Show rule validation: Apply for `6` days (`L102`) and try to approve it -> System blocks approval (`6 > 3`).

### Step 5: Summary & Audit Log Verification (30 Seconds)
1. In Manager Menu, select **4 (View Attendance Summary & Audit Log)**.
2. Show the updated Team Summary and the chronological System Audit Log.
