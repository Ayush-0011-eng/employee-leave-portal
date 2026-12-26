import gc
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
import repository as repo


class TestLeavePortal(unittest.TestCase):
    def setUp(self):
        repo.DB_PATH = os.path.join("data", f"test_{self._testMethodName}.db")
        if os.path.exists(repo.DB_PATH):
            try:
                os.remove(repo.DB_PATH)
            except PermissionError:
                pass
        repo.init_db()

    def tearDown(self):
        gc.collect()
        if os.path.exists(repo.DB_PATH):
            try:
                os.remove(repo.DB_PATH)
            except PermissionError:
                pass

    def test_01_add_employee_and_duplicate_block(self):
        ok, _ = repo.add_employee("E101", "Asha", 5)
        self.assertTrue(ok)
        emp = repo.get_employee("E101")
        self.assertEqual(emp["name"], "Asha")
        self.assertEqual(emp["leave_balance"], 5)

        ok_dup, _ = repo.add_employee("E101", "Asha Duplicate", 5)
        self.assertFalse(ok_dup)

    def test_02_apply_and_approve_leave_deducts_balance(self):
        repo.add_employee("E101", "Asha", 5)
        ok_apply, _ = repo.apply_leave("E101", 2)
        self.assertTrue(ok_apply)

        ok_approve, _ = repo.decide_leave("L101", "A")
        self.assertTrue(ok_approve)

        emp = repo.get_employee("E101")
        self.assertEqual(emp["leave_balance"], 3)

    def test_03_block_leave_exceeding_balance(self):
        repo.add_employee("E101", "Asha", 5)
        repo.apply_leave("E101", 6)

        ok_approve, msg = repo.decide_leave("L101", "A")
        self.assertFalse(ok_approve)
        self.assertIn("exceeds available balance", msg)

        emp = repo.get_employee("E101")
        self.assertEqual(emp["leave_balance"], 5)

    def test_04_reject_leave_keeps_balance_unchanged(self):
        repo.add_employee("E101", "Asha", 5)
        repo.apply_leave("E101", 2)

        ok_reject, _ = repo.decide_leave("L101", "R")
        self.assertTrue(ok_reject)

        emp = repo.get_employee("E101")
        self.assertEqual(emp["leave_balance"], 5)

    def test_05_attendance_and_audit_log(self):
        repo.add_employee("E101", "Asha", 5)
        repo.mark_attendance("E101", "P")

        summary = repo.get_attendance_summary("E101")
        self.assertEqual(summary["Present"], 1)
        self.assertEqual(summary["Absent"], 0)

        logs = repo.get_audit_logs()
        self.assertGreaterEqual(len(logs), 2)


if __name__ == "__main__":
    unittest.main()
