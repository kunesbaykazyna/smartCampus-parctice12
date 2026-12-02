import sys, os, unittest
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from checker import check_availability, BOOKINGS

NOW = datetime(2027, 1, 1, 8, 0)
D = lambda h, m=0: datetime(2027, 1, 12, h, m)


class DurationFeedback(unittest.TestCase):
    def test_121_message(self):
        r = check_availability("A101", D(12), 121, NOW)
        self.assertFalse(r.available)
        self.assertIn("1 to 120", r.message)
        self.assertIn("121", r.message)

    def test_0_message(self):
        r = check_availability("A101", D(12), 0, NOW)
        self.assertFalse(r.available)
        self.assertIn("1 to 120", r.message)

    def test_negative_message(self):
        r = check_availability("A101", D(12), -5, NOW)
        self.assertFalse(r.available)
        self.assertIn("-5", r.message)

    def test_120_still_valid(self):
        self.assertTrue(check_availability("A101", D(12), 120, NOW).available)

    def test_text_duration(self):
        r = check_availability("A101", D(12), "abc", NOW)
        self.assertFalse(r.available)
        self.assertIn("whole number", r.message)

    def test_121_does_not_change_bookings(self):
        before = tuple(BOOKINGS)
        check_availability("A101", D(12), 121, NOW)
        self.assertEqual(before, BOOKINGS)


if __name__ == "__main__":
    unittest.main()
