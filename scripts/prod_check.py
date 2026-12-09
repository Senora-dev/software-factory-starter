"""Production-like check: run what real users receive, not what an admin test sees.

Run it with:  python scripts/prod_check.py
It exits with code 1 if any user received a row they are not allowed to see.
"""
from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from taskboard import digest, seed  # noqa: E402
from taskboard.permissions import rows_for  # noqa: E402


def main() -> int:
    project = seed.project()
    mails = digest.weekly_digest(project, seed.USERS)
    problems = 0
    for user in seed.USERS.values():
        if user.email not in mails:
            continue
        allowed = {t.id for t in rows_for(user, project)}
        got = {row["task_id"] for row in csv.DictReader(io.StringIO(mails[user.email]))}
        extra = sorted(got - allowed)
        status = "OK  " if not extra else "LEAK"
        print(f"{status} {user.name:<6} received {sorted(got)}" + (f"  not allowed: {extra}" if extra else ""))
        problems += bool(extra)
    print()
    print("All recipients saw only their own rows." if not problems else f"{problems} recipient(s) received rows they may not see.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
