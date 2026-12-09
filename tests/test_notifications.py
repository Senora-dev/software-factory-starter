from datetime import datetime, timedelta, timezone

from taskboard.models import Alert, Pause
from taskboard.notifications import should_notify
from taskboard import seed

NOW = datetime(2026, 3, 2, 9, 0, tzinfo=timezone.utc)
COMMENT = Alert("a-1", "p-billing", "New comment on t-1", kind="comment")


def test_paused_user_gets_no_comment_alert():
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False


def test_pause_is_personal():
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.LIOR, p, COMMENT, pauses, NOW) is True
