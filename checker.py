"""Smart Campus Room Availability Checker (code-based version). Fictional data only."""
from dataclasses import dataclass
from datetime import datetime, timedelta

MAX_DURATION = 120

# Fictional existing bookings: (room, start, end)
BOOKINGS = (
    ("A101", datetime(2027, 1, 12, 10, 0), datetime(2027, 1, 12, 11, 0)),
    ("A101", datetime(2027, 1, 12, 14, 0), datetime(2027, 1, 12, 15, 30)),
    ("B202", datetime(2027, 1, 12, 9, 0), datetime(2027, 1, 12, 10, 0)),
)
BLOCKED_ROOMS = frozenset({"C303"})


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


def check_availability(room, start, duration, now, bookings=BOOKINGS, blocked=BLOCKED_ROOMS):
    # AC6: understandable feedback for invalid input
    if not isinstance(room, str) or not room.strip():
        return Result(False, "Room is required.")
    if not isinstance(start, datetime):
        return Result(False, "Start time is invalid.")
    # AC2: duration > 0 and <= 120
    if isinstance(duration, bool) or not isinstance(duration, int):
        return Result(False, "Duration must be a whole number of minutes.")
    if duration <= 0 or duration > MAX_DURATION:
        return Result(False, f"Duration must be from 1 to {MAX_DURATION} minutes. You entered {duration} minutes.")
    # AC1: start must be in the future
    if start <= now:
        return Result(False, "Start time must be in the future.")
    # AC4: blocked room
    if room in blocked:
        return Result(False, "Room is blocked.")
    end = start + timedelta(minutes=duration)
    # AC3: overlap (adjacent intervals are allowed)
    for b_room, b_start, b_end in bookings:
        if b_room == room and start < b_end and end > b_start:
            return Result(False, "Room is already booked for this time.")
    # AC5: clear result; bookings are never modified
    return Result(True, "Room is available.")
