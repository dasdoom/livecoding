"""
Python Live Coding Interview

"""

from __future__ import annotations

import functools
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Iterator


# ---------------------------------------------------------------------------
# Enums & Exceptions
# ---------------------------------------------------------------------------

class MeetingStatus(Enum):
    SCHEDULED = "scheduled"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class SchedulingError(Exception):
    """Base exception for scheduling problems."""


class TimeConflictError(SchedulingError):
    """Raised when a new meeting overlaps with an existing one."""

    # Task 1:
    # Add an attribute `conflicting_meeting` of type Meeting to this exception,
    # and override __str__ to return a clear message like:
    #   "Time conflict with: <meeting title> at <start_time>"
    pass


class MeetingNotFoundError(SchedulingError):
    """Raised when a meeting with given id does not exist."""
    pass


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------

@dataclass
class Attendee:
    name: str
    email: str

    # Task 2:
    # Two Attendee instances should be considered equal if they have the same email,
    # regardless of their name. This allows us to store attendees in a set without duplicates.


@dataclass
class Meeting:
    id: int
    title: str
    start_time: datetime
    end_time: datetime
    attendees: set[Attendee] = field(default_factory=set)
    status: MeetingStatus = MeetingStatus.SCHEDULED

    def __post_init__(self) -> None:
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")

    def overlaps_with(self, other: Meeting) -> bool:
        # Task 3:
        # Return True if this meeting overlaps in time with `other`.
        # Meetings that are back-to-back (end == start) are NOT considered a conflict.
        raise NotImplementedError

    def duration_minutes(self) -> int:
        """Returns meeting duration in whole minutes."""
        # Task 4:
        # Calculate the duration of the meeting in minutes.
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"<Meeting id={self.id} title={self.title!r} start={self.start_time}>"


# ---------------------------------------------------------------------------
# Decorator
# ---------------------------------------------------------------------------

def only_scheduled(method):
    # Task 5:
    # Write a decorator that:
    #   - wraps Calendar methods that take meeting_id as the first argument
    #   - before calling the method, checks that the meeting exists AND has status SCHEDULED
    #   - if the meeting does not exist — raises MeetingNotFoundError
    #   - if the status is not SCHEDULED — raises SchedulingError with text:
    #       "Meeting <id> is not in SCHEDULED status"
    #   - use functools.wraps
    @functools.wraps(method)
    def wrapper(*args, **kwargs):
        raise NotImplementedError
    return wrapper


# ---------------------------------------------------------------------------
# Calendar (main storage)
# ---------------------------------------------------------------------------

class Calendar:
    def __init__(self) -> None:
        self._meetings: dict[int, Meeting] = {}
        self._next_id: int = 1

    # -- Write methods -------------------------------------------------------

    def schedule(
        self,
        title: str,
        start_time: datetime,
        end_time: datetime,
        attendees: set[Attendee] | None = None
    ) -> Meeting:
        # Task 6:
        # Create a new meeting and save it in self._meetings.
        # Requirements:
        #   - id should be taken from self._next_id (after saving, increment it by 1)
        #   - if the new meeting overlaps with any SCHEDULED meeting —
        #     raise TimeConflictError (use tasks 1 and 3)
        #   - attendees can be None — then use an empty set
        #   - return the created Meeting
        raise NotImplementedError

    @only_scheduled
    def cancel(self, meeting_id: int) -> Meeting:
        # Task 7:
        # Mark the meeting as CANCELLED and return it.
        raise NotImplementedError

    @only_scheduled
    def complete(self, meeting_id: int) -> Meeting:
        """Mark meeting as COMPLETED."""
        meeting = self._meetings[meeting_id]
        meeting.status = MeetingStatus.COMPLETED
        return meeting

    @only_scheduled
    def add_attendee(self, meeting_id: int, attendee: Attendee) -> Meeting:
        """Add attendee to a scheduled meeting."""
        meeting = self._meetings[meeting_id]
        meeting.attendees.add(attendee)
        return meeting

    # -- Read / iteration methods --------------------------------------------

    def get(self, meeting_id: int) -> Meeting:
        """Return meeting by id or raise MeetingNotFoundError."""
        if meeting_id not in self._meetings:
            raise MeetingNotFoundError(f"Meeting {meeting_id} not found")
        return self._meetings[meeting_id]

    def upcoming(self, after: datetime | None = None) -> Iterator[Meeting]:
        # Task 8:
        # Return a generator that yields meetings with status SCHEDULED, sorted by start_time (soonest first).
        # If `after` is provided, include only meetings with start_time > after.
        raise NotImplementedError

    def by_attendee(self, email: str) -> Iterator[Meeting]:
        # Task 9:
        # Return a generator that yields all meetings (any status) where there is an attendee with the given email.
        raise NotImplementedError

    def total_scheduled_minutes(self) -> int:
        # Task 10:
        # Return the total duration in minutes of all meetings with status SCHEDULED.
        raise NotImplementedError

    def __len__(self) -> int:
        """Total number of meetings (all statuses)."""
        return len(self._meetings)

    def __contains__(self, meeting_id: int) -> bool:
        return meeting_id in self._meetings

    def __iter__(self) -> Iterator[Meeting]:
        # Task 11:
        # Implement iteration over Calendar that yields all meetings in order of their id (ascending).
        raise NotImplementedError


# ---------------------------------------------------------------------------
# Smoke test - uncomment to run
# ---------------------------------------------------------------------------

# if __name__ == "__main__":
#     from datetime import timedelta
#
#     cal = Calendar()
#
#     alice = Attendee("Alice", "alice@example.com")
#     bob = Attendee("Bob", "bob@example.com")
#
#     now = datetime(2025, 6, 1, 10, 0)
#
#     m1 = cal.schedule("Standup", now, now + timedelta(minutes=30), {alice, bob})
#     m2 = cal.schedule("Planning", now + timedelta(hours=1), now + timedelta(hours=2), {alice})
#
#     print(f"Scheduled {len(cal)} meetings")
#
#     # Should raise TimeConflictError
#     try:
#         cal.schedule("Overlap", now + timedelta(minutes=15), now + timedelta(minutes=45))
#     except TimeConflictError as e:
#         print(f"Caught: {e}")
#
#     # Upcoming generator
#     for m in cal.upcoming():
#         print(f"  Upcoming: {m.title} ({m.duration_minutes()} min)")
#
#     # Cancel + check
#     cal.cancel(m1.id)
#     print(f"After cancel: {cal.get(m1.id).status}")
#
#     # By attendee
#     print("Alice's meetings:")
#     for m in cal.by_attendee("alice@example.com"):
#         print(f"  {m}")
#
#     print(f"Total scheduled minutes: {cal.total_scheduled_minutes()}")
#
#     # Iterate calendar
#     print("All meetings:")
#     for m in cal:
#         print(f"  {m}")
