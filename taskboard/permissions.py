"""Who can see what. Decision record: docs/decisions/D-7-row-visibility.md"""
from __future__ import annotations

from .models import Project, Task, User


def can_see(user: User, task: Task) -> bool:
    if user.is_admin:
        return True
    if task.confidential:
        return task.assignee_id == user.id
    return True


def rows_for(user: User, project: Project) -> list[Task]:
    """The tasks of a project that this user is allowed to see."""
    if user.id not in project.member_ids and not user.is_admin:
        return []
    return [t for t in project.tasks if can_see(user, t)]


def all_rows(project: Project) -> list[Task]:
    """Every task, with no permission check. Internal use only."""
    return list(project.tasks)
