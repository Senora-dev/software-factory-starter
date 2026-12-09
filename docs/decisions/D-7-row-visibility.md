# D-7 · Who can see which tasks

- **Version:** v1 · **Owner:** Lior (security) · **Date:** 2026-01-12

## Rule
1. A project member sees every task in the project that is not confidential.
2. A confidential task is visible only to its assignee and to admins.
3. Anything that leaves the app with task data (a CSV export, an email, an API response) must contain only the rows the **receiving user** may see. Use `rows_for(user, project)`. `all_rows()` is for internal maintenance only.
4. A job that runs with no signed-in user (for example a scheduled email) must decide, per recipient, which rows that recipient may see.

## Evidence a change must bring
- A test with at least two non-admin users, where one of them must **not** see a confidential row.
- Tests that only run as an admin do not count as evidence for this rule.
