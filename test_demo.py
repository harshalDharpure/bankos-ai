import unittest
from demo import run

class DemoTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertFalse(run('reviewer')['real_money_moved'])
        self.assertEqual(run('reviewer')['status'], 'awaiting authorized approval')
        self.assertEqual(run('approver')['status'], 'approved for simulation')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run("unknown")

if __name__ == "__main__": unittest.main()
