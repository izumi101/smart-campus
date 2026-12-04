"""Smart Campus Room Availability Checker (fictional data only)."""
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Iterable, Optional

MAX_DURATION_MIN = 120


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


class RoomChecker:
    """Checks a requested slot against existing bookings. Never mutates them (AC5)."""

    def __init__(self, bookings: Iterable[Booking], blocked_rooms: Iterable[str],
                 now: Optional[datetime] = None):
        self._bookings = tuple(bookings)
        self._blocked = frozenset(blocked_rooms)
        self._now = now

    def check(self, room: str, start: datetime, duration_min) -> Result:
        now = self._now or datetime.now()
        if start <= now:                                        # AC1
            return Result(False, "Start time must be in the future.")
        if not isinstance(duration_min, int):                   # AC6
            return Result(False, "Duration must be a whole number of minutes.")
        if duration_min <= 0 or duration_min > MAX_DURATION_MIN:  # AC2
            return Result(False, f"Duration must be between 1 and {MAX_DURATION_MIN} "
                                 f"minutes (you requested {duration_min}).")
        if room in self._blocked:                               # AC4
            return Result(False, f"Room {room} is blocked.")
        end = start + timedelta(minutes=duration_min)
        for b in self._bookings:                                # AC3
            if b.room == room and start < b.end and b.start < end:
                return Result(False, f"Room {room} is already booked at that time.")
        return Result(True, f"Room {room} is available.")      # AC5
