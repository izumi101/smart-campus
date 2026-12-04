import unittest
from datetime import datetime, timedelta

from smart_campus import Booking, RoomChecker

NOW = datetime(2026, 12, 7, 9, 0)
T10 = datetime(2026, 12, 7, 10, 0)


def make():
    bookings = [Booking("A101", T10, T10 + timedelta(minutes=60))]
    return RoomChecker(bookings, blocked_rooms=["B202"], now=NOW), bookings


class AcceptanceTests(unittest.TestCase):
    def test_ac1_past_start_rejected(self):
        c, _ = make()
        self.assertFalse(c.check("C303", NOW - timedelta(minutes=1), 30).available)

    def test_ac2_duration_boundaries(self):
        c, _ = make()
        self.assertFalse(c.check("C303", T10, 0).available)
        self.assertTrue(c.check("C303", T10, 120).available)
        self.assertFalse(c.check("C303", T10, 121).available)

    def test_ac2_121_minutes_has_actionable_message(self):
        """Regression test for Issue #2 (feedback for duration > 120)."""
        c, _ = make()
        r = c.check("C303", T10, 121)
        self.assertFalse(r.available)
        self.assertIn("between 1 and 120", r.message)
        self.assertIn("121", r.message)

    def test_ac3_overlap_unavailable(self):
        c, _ = make()
        self.assertFalse(c.check("A101", T10 + timedelta(minutes=30), 30).available)

    def test_ac3_adjacent_intervals_available(self):
        c, _ = make()
        self.assertTrue(c.check("A101", T10 + timedelta(minutes=60), 30).available)
        self.assertTrue(c.check("A101", T10 - timedelta(minutes=30), 30).available)

    def test_ac4_blocked_room_unavailable(self):
        c, _ = make()
        self.assertFalse(c.check("B202", T10, 30).available)

    def test_ac5_bookings_unchanged(self):
        c, bookings = make()
        before = list(bookings)
        c.check("A101", T10, 30)
        c.check("C303", T10, 30)
        self.assertEqual(before, bookings)

    def test_ac6_non_integer_duration_feedback(self):
        c, _ = make()
        r = c.check("C303", T10, "abc")
        self.assertFalse(r.available)
        self.assertIn("whole number", r.message)


if __name__ == "__main__":
    unittest.main()
