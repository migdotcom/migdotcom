import tempfile
import unittest

from replay import run_demo


class ReplayTests(unittest.TestCase):
    def run_case(self, crash):
        with tempfile.TemporaryDirectory() as directory:
            result = run_demo(directory, crash=crash)
        self.assertEqual(result["initial_lag"], 4)
        self.assertEqual(result["interrupted_lag"], 4)
        self.assertEqual(result["interrupted_applied"], int(crash))
        self.assertEqual(result["final_lag"], 0)
        self.assertEqual(result["duplicates"], int(crash))
        self.assertEqual(result["accounts"], [("alice", 2, 1500), ("bob", 2, 1200)])
        self.assertEqual((result["orders"], result["total_cents"]), (4, 2700))
        self.assertTrue(result["reconciled"])

    def test_crash_and_replay(self):
        self.run_case(True)

    def test_no_crash(self):
        self.run_case(False)


if __name__ == "__main__":
    unittest.main()
