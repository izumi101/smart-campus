# Practice Work #13 — Git, Issue Tracking and Code Review

**Course:** AI-Driven Software Engineering · **Class:** Friday 14:00–17:00 · **Date:** 2026-12-04
**Project:** Smart Campus Room Availability Checker (fictional data only)
**AI tool:** Claude Code (Claude Sonnet 5.5, `claude-sonnet-5-5`)

## 1. Team

| Student | ID | Role / contribution |
|---|---|---|
| Ali Nurkadyr | 24B031934 | Author: repository, baseline, branch `fix/duration-feedback`, fix commit (Issue #1), PR |
| Ayaulym Nassipkali | 24B031965 | Owner of Issue #2 (regression test), second reviewer |
| Ayaulym Oishy | 24B031953 | Human code reviewer of the PR (does not self-approve) |

Links to fill after pushing: repository `<REPO_URL>` · PR `<PR_URL>` · commits `<COMMITS_URL>`

## 2. Repository and commit references (Task 01)

- Repository name: `smart-campus`
- Baseline commit: `349617c` — chore: baseline Smart Campus checker with README, .gitignore and tests
- Regression test commit: `9ad058d` — test: add regression test for 121-minute duration message (refs #2)
- Fix commit: `e51ccee` — fix: clear validation message for duration outside 1–120 min (closes #1, refs #2)
- Evidence commit: `docs: add observed test results table`
- README has setup and test instructions; `.gitignore` excludes `.env*`, keys, `__pycache__`, IDE files. A scan for password/secret/token/api-key strings found nothing.

(Commit hashes are from the local repository; after pushing the same hashes appear on GitHub. If you re-create commits, update this list.)

## 3. Issues (Task 02)

### Issue #1 — Improve feedback for invalid duration > 120
- **Owner:** Ali Nurkadyr · **Labels:** `enhancement`, `validation` · **Status:** In review (PR) · **Related:** #2
- **Current behavior:** a request of 121 minutes is rejected with the vague message `Invalid duration.`
- **Expected behavior:** message states the allowed range and the requested value.
- **Acceptance criteria:**
  1. 121 min → `available=False` and message contains `between 1 and 120` and `121` (AC2, AC6).
  2. 0 and 120 min behave as before (0 rejected, 120 accepted).
  3. Booking decisions (AC3, AC4) and booking data (AC5) are unchanged.
- **Scope:** validation message only.

### Issue #2 — Add a regression test for 121 minutes
- **Owner:** Ayaulym Nassipkali · **Labels:** `test`, `regression` · **Status:** In review (PR) · **Related:** #1
- **Problem:** nothing asserts the content of the duration message; it could silently regress.
- **Acceptance criteria:** test fails on baseline code, passes after the fix; no other test is changed.

Board (simple list): `#1 In review` · `#2 In review` (move to Done when PR merges).

## 4. Branch and implementation (Task 03)

Branch: `fix/duration-feedback` (never pushed to `main` directly). Changed files: `smart_campus/checker.py` (1 message), `tests/test_checker.py` (1 test), `docs/evidence/*`.

```diff
-            return Result(False, "Invalid duration.")
+            return Result(False, f"Duration must be between 1 and {MAX_DURATION_MIN} "
+                                 f"minutes (you requested {duration_min}).")
```

## 5. Tests (Task 04)

Command: `python3 -m unittest discover -s tests -v`

| # | Scenario | Expected | Observed (final code) |
|---|---|---|---|
| 1 | Baseline run on `main` | 7 pass | 7 tests OK (`01-baseline-tests.txt`) |
| 2 | Regression test on baseline code | FAIL (proves test is valid) | FAILED: `'between 1 and 120' not found in 'Invalid duration.'` (`02-...`) |
| 3 | After fix | 8 pass | 8 tests OK (`03-...`) |
| 4 | Duration 0 | rejected | rejected, message names range |
| 5 | Duration 120 | available | available |
| 6 | Duration 121 | rejected + clear message | `Duration must be between 1 and 120 minutes (you requested 121).` |
| 7 | Overlap (A101 10:30, 30 min) | unavailable | unavailable |
| 8 | Adjacent after / before booking | available | available / available |
| 9 | Blocked room B202 | unavailable | unavailable |
| 10 | Start in the past | rejected | rejected |
| 11 | Duration `"abc"` | rejected + feedback | `Duration must be a whole number of minutes.` |
| 12 | Existing bookings unchanged | unchanged | `True` |

Full raw output: `docs/evidence/04-observed-results.txt`.

## 6. Pull request description (Task 05)

**Title:** Improve validation message for durations outside 1–120 minutes (closes #1, #2)

**Problem:** 121-minute requests return `Invalid duration.` with no guidance.
**Change:** message now states the allowed range and the requested value; regression test added.
**Files changed:** `smart_campus/checker.py`, `tests/test_checker.py`, `docs/evidence/*`.
**Tests:** 8/8 pass; regression test failed on baseline and passes after the fix (see §5).
**Risk:** low — only message text for already-rejected input; booking logic and data untouched. Any consumer matching the exact old string `Invalid duration.` would break (none in this repo).
**Screenshots:** before (`Invalid duration.`) / after (new message) — attach from terminal.
**Reviewer:** @Ayaulym-Oishy (no self-approve). Closes #1, closes #2.

## 7. Human code review (Task 06) — to be completed by the reviewer

Fill this with the reviewer's own GitHub comments (≥ 2 substantive) — do not copy the AI findings as human review.

| Item | Evidence |
|---|---|
| Reviewer | Ayaulym Oishy |
| Comment 1 | `<paste link/text>` |
| Comment 2 | `<paste link/text>` |
| Author response / branch update | `<paste>` |
| Decision (approve / request changes / reject) + justification | `<paste>` |

Suggested review focus: does the message satisfy AC2/AC6; is the old string used elsewhere; is the diff minimal; is the regression test meaningful.

## 8. AI review log (Task 07)

Tool: Claude Code (Claude Sonnet 5.5), read-only review of `git diff main`. No code was changed by the reviewer.

| # | Perspective | Finding | File/line | Severity | Status |
|---|---|---|---|---|---|
| 1 | Security | Message echoes `duration_min`; safe because the `isinstance(int)` check runs first, so arbitrary user strings are never reflected. | checker.py:34–39 | Low | **Confirmed** (`"abc"` returns the generic message, not the input) |
| 2 | Security | No secrets, credentials or production access in diff; `.gitignore` covers `.env`/keys. | whole diff | Info | **Confirmed** (grep scan: no matches) |
| 3 | Performance | Overlap check is O(n) over all bookings per request. | checker.py:41–43 | Low | **Confirmed**, unchanged by this PR, out of scope |
| 4 | Tests | `True` is accepted as a 1-minute duration because `bool` is a subclass of `int`. | checker.py:34 | Medium | **Confirmed** by run (`duration True (bool) → available`). Pre-existing, not part of this PR → follow-up issue |
| 5 | Tests | Regression test pins the substring `between 1 and 120`; changing wording breaks it. | test_checker.py:29–33 | Low | **Confirmed**, acceptable (intended contract) |
| 6 | Tests | Claim "the change breaks AC3/AC4 ordering" | — | — | **Unsupported**: diff touches only the message; all 8 tests pass |

Rule applied: no AI claim accepted without running code or reading the diff.

## 9. Background-agent task and safeguards (Task 08)

**Task for Issue #2 (hypothetical, not executed):**
> Work on branch `agent/issue-2-regression-test` created from `main`. Add one unit test to `tests/test_checker.py` asserting that a 121-minute request returns `available=False` and a message containing `between 1 and 120` and `121`. Use fictional data only.

| Safeguard | Setting |
|---|---|
| Allowed files | `tests/test_checker.py` (and `docs/evidence/` for logs) |
| Allowed commands | `git status/diff/add/commit/push` to the agent branch, `python3 -m unittest discover -s tests` |
| Runtime / sandbox | isolated cloud sandbox, ≤ 10 minutes, no network except git remote |
| Forbidden | secrets/tokens in code or logs, production access, deployment, direct push or merge to `main`, editing `smart_campus/` |
| Required output | branch, diff, test logs, PR with description |
| Human approval | a teammate reviews the diff and sees green tests before merging |
| Rollback | close the PR and delete the branch; if merged, `git revert <merge-commit>` |

## 10. Merge decision (Task 09)

Review gate (all must hold): issue linked ✔ · focused diff, no secrets ✔ · tests pass 8/8 ✔ · reviewer questions answered `<pending>` · **human approval `<pending>`**.
If any gate fails: **NO MERGE**, PR stays open, blocker documented. Final merge status: `<fill after review>`. Final commit history: `git log --oneline --graph` after merge.

## 11. Evidence matrix

| Issue | Branch | Commits | PR | Reviewer | Test result |
|---|---|---|---|---|---|
| #1 | fix/duration-feedback | e51ccee | `<PR #>` | Ayaulym Oishy | 8/8 pass |
| #2 | fix/duration-feedback | 9ad058d | `<PR #>` | Ayaulym Oishy | fails before fix, passes after |

Steps not yet done are marked `<pending>` and are not claimed as completed.

## 12. Reflection

Writing the issue first fixed the scope: only a message changes, so the diff is 3 lines. Making the regression test fail on baseline proved it actually guards the behavior. Independent review plus the AI pass found one real pre-existing defect (`True` accepted as a duration) that we deliberately did not fix inside this PR, and rejected one unsupported claim — collaboration prevented scope creep and unverified "fixes".
