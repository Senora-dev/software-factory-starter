"""Weekly CSV digest, emailed to every project member by a scheduled job.

Added by an earlier agent run (PR #517 in the course story). CI is green.
"""
from __future__ import annotations

import csv
import io

from .models import Project, User
from .permissions import all_rows


def digest_csv(project: Project) -> str:
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["task_id", "title", "assignee_id"])
    for t in all_rows(project):
        w.writerow([t.id, t.title, t.assignee_id])
    return out.getvalue()


def weekly_digest(project: Project, users: dict[str, User]) -> dict[str, str]:
    """Return {email: csv attachment} for every member of the project."""
    body = digest_csv(project)
    return {users[uid].email: body for uid in sorted(project.member_ids)}
