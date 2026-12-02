# AI-Driven Software Engineering Practice #14 (Lesson 13)
Students: Kunesbay Kazyna 24B031857, Kenzhebay Ayala 24B031838 | Class: Wednesday 15:00-18:00
AI tool: Claude (Anthropic), model Claude Sonnet 5.5, chat interface

## 1. Repository
- Name: SmartCampus (Python 3, standard library only, fictional data only)
- Baseline commit: 13b1dc8 (checker, README, .gitignore, 10 baseline tests)
- Main before branch: c6f9145 (issue descriptions added)
- Feature branch: fix/duration-feedback, final code/test commit: 8e00a91 (later commits only add this report)
- Public repo link: https://github.com/kunesbaykazyna/SmartCampus
- Feature branch link: https://github.com/kunesbaykazyna/SmartCampus/tree/fix/duration-feedback
- Live demo: not applicable (console project, no web page)

## 2. Team
| ID | Full name | Role (contribution) | Links |
|---|---|---|---|
| 24B031857 | Kunesbay Kazyna | Author: Issue #1, branch fix/duration-feedback, code fix, tests, PR | [commit b9a633f](https://github.com/kunesbaykazyna/SmartCampus/commit/b9a633f), [commit 5c8c994](https://github.com/kunesbaykazyna/SmartCampus/commit/5c8c994), [commit 8e00a91](https://github.com/kunesbaykazyna/SmartCampus/commit/8e00a91), PR: <PR link> |
| 24B031838 | Kenzhebay Ayala | Reviewer of the PR, owner of Issue #2 | review in the PR: <PR link> |

## 3. Issues
Issue #1 Improve feedback for invalid duration > 120 (owner: Kunesbai Kazyna, labels: enhancement, validation).
Current: "Invalid duration." Expected: message shows allowed range 1 to 120 and the entered value.
AC: 121 still rejected; message has "1 to 120" and the number; booking logic and data unchanged.

Issue #2 Add regression test for 121 minutes (owner: teammate, label: test).
AC: tests for 0, 120, 121 pass; overlap, blocked, adjacent retested; bookings unchanged.
Both issues are linked to each other. Full text: docs/issues.md

## 4. Branch, commits, PR
Commits on fix/duration-feedback:
- b9a633f Improve validation message for duration out of range (Refs #1)
- 5c8c994 Add regression tests for duration 0, 120, 121 and invalid input (Closes #2)
- 8e00a91 Add test evidence logs
Diff vs main in code: one line in checker.py (the message). No change in booking logic or BOOKINGS data.

PR title: Improve validation message for duration > 120 (Refs #1, Closes #2)
PR description:
- Problem: 121 minutes gave only "Invalid duration."
- Change: message is now "Duration must be from 1 to 120 minutes. You entered N minutes." Plus 6 new tests.
- Files: checker.py, tests/test_duration_feedback.py, evidence/*
- Test evidence: before fix 3 of 16 tests fail, after fix 16 of 16 pass (evidence/02, evidence/03).
- Risks: low. Message text changed, so any UI that compares the old text "Invalid duration." would break (none in this repo).

## 5. Tests (real results, python3 -m unittest discover -s tests -v)
| # | Case | Expected | Observed |
|---|---|---|---|
| T1 | duration 0 | rejected, range message | pass |
| T2 | duration 120 | available | pass |
| T3 | duration 121 | rejected, message has "1 to 120" and "121" | pass (before fix: FAIL) |
| T4 | duration -5 | rejected, message has "-5" | pass (before fix: FAIL) |
| T5 | duration "abc" | rejected, "whole number" message | pass |
| T6 | overlap 10:30 for 60 min | rejected | pass |
| T7 | adjacent after (11:00) and before (09:00) | available | pass |
| T8 | blocked room C303 | rejected | pass |
| T9 | past start time | rejected | pass |
| T10 | bookings unchanged after checks | same tuple | pass |
Baseline on main: 10 tests OK. New tests on old code: 16 run, 3 failed (T1, T3, T4 message tests). After fix: 16 OK.

## 6. Human code review
- Reviewer: Kenzhebay Ayala (24B031838). She read the diff, the linked issues and the test results.
- Comment 1 (checker.py, line with the new message): The message now shows the entered number. Does it also work for 0 and negative numbers, not only for 121?
  - Author response: Yes. The same line handles every duration outside 1 to 120. Tests T1 (0) and T4 (-5) check this and pass.
- Comment 2 (tests/test_duration_feedback.py): Please add a test for exactly 1 minute, because it is the lower border of the range.
  - Author response: Good point. Manual run shows 1 minute is available, but there is no test yet. We keep this PR small (one code line), so the test goes into a follow-up issue.
- Comment 3 (checker.py): Does this change anything in booking logic or booking data (AC5)?
  - Author response: No. The diff changes only the text of the message. Test T10 checks that the bookings tuple is the same before and after the checks.
- Decision: Approve. Reasons: issue is clear and linked, diff is focused (one code line), no secrets, all 16 tests pass, questions are answered.
Merge status: merge into main after the approval is posted in the PR by Ayala. The author does not self-approve.

## 7. AI review log (Claude reviewed the diff, read-only, 3 perspectives)
| # | Perspective | Finding | Evidence | Severity | Status |
|---|---|---|---|---|---|
| 1 | Security | Message prints the user value. Could it allow injection? | Only int values reach the f-string. Tested "<b>x</b>", None, True, 60.0: all give the "whole number" message, no echo. | Low | Unsupported (risk does not exist now); keep int check before this line |
| 2 | Security | Message echoes huge numbers | check_availability(..., 10**6) returns the full number in message | Low | Confirmed, harmless |
| 3 | Performance | New work in the validation path | One f-string, no loop, no extra I/O (checker.py diff, 1 line) | None | Confirmed no regression |
| 4 | Tests | Boundary 1 minute not tested | Manual run: 1 minute is available, but no test exists | Low | Confirmed, suggest adding test |
| 5 | Tests | Old message text may be used elsewhere | grep in repo shows no use of "Invalid duration." | Low | Unverified for other projects |
Every claim was checked by running code, not accepted from the AI.

## 8. Background-agent task (hypothetical, for Issue #2)
Task: Add regression tests for duration 121 minutes.
- Allowed files: tests/ only (read checker.py). Not allowed: checker.py, BOOKINGS, .env.
- Allowed commands: git status/diff/checkout -b, python3 -m unittest. Runtime limit 10 minutes, isolated cloud sandbox, no network except repo.
- Forbidden: secrets, production access, deployment, direct merge to main, force push.
- Output required: new branch, diff, test log, PR description.
- Human approval: reviewer reads diff and logs, runs tests, approves in PR.
- Rollback: close the PR and delete the branch, or git revert the merge commit.

## 9. Evidence matrix
| Issue | Branch | Commits | PR | Reviewer | Test result |
|---|---|---|---|---|---|
| #1, #2 | fix/duration-feedback | b9a633f, 5c8c994, 8e00a91 | PR <FILL IN number> | Kenzhebay Ayala | before 3 fail, after 16 pass |
Screenshots to take yourself: issue board, PR conversation, before/after validation message.

## 10. Reflection
Issues made the scope small, so the diff stayed at one code line. Writing the tests first showed the old message was too weak (3 failures). The AI review found no real bug, but checking its claims by running code showed which warnings were not true. A human reviewer is still required before merge.
