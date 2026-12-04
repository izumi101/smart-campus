# Smart Campus Room Availability Checker

Small Python library that decides whether a campus room is available for a requested slot.
Fictional data only. No dependencies (Python 3.9+).

## Setup
```bash
git clone <repo-url> && cd smart-campus
python3 -m unittest discover -s tests -v
```

## Acceptance criteria
- AC1 start time is in the future
- AC2 duration is > 0 and <= 120 minutes
- AC3 overlapping bookings are unavailable
- AC4 blocked room is unavailable
- AC5 result is clear; bookings remain unchanged
- AC6 invalid inputs show understandable feedback

## Workflow
Issue -> branch -> commit -> pull request -> review -> tests -> merge. Never push directly to `main`.
