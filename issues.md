# Issues (copy these into GitHub Issues)

## Issue #1: Improve feedback for invalid duration > 120
Owner: Kunesbai Kazyna (author) | Labels: enhancement, validation | Status: In review
Current behavior: 121 minutes shows only "Invalid duration."
Expected behavior: message says the allowed range and the entered value.
Acceptance criteria:
- AC2/AC6: duration 121 is still rejected.
- Message contains "1 to 120" and the entered number.
- Booking logic and booking data unchanged (AC5).
Related: #2

## Issue #2: Add regression test for 121 minutes
Owner: Teammate (reviewer) | Labels: test | Status: In review
Acceptance criteria:
- Tests for duration 0, 120, 121 exist and pass.
- Overlap, blocked room and adjacent intervals are retested.
- Existing bookings are checked as unchanged.
Related: #1
