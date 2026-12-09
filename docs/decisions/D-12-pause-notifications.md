# D-12 · Pausing project notifications

- **Version:** v2 · **Owner:** Product owner · **Date:** 2026-02-20
- **Changed in v2:** urgent alerts break through a pause (v1 muted everything).

## Rule
1. A user can pause notifications from one project for 7 days.
2. A pause is personal: other members keep receiving notifications as usual.
3. Urgent alerts (`alert.urgent == True`) are always delivered, even during a pause.
4. The pause ends 7 days later, at the same local time, in the user's own time zone.

## Evidence a change must bring
- Two users on the same project: one paused, one not.
- An urgent alert reaching a paused user.
- Notifications resuming at the right time after the pause ends.
