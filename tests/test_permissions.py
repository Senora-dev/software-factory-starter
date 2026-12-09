from taskboard import seed
from taskboard.permissions import rows_for


def test_member_sees_own_confidential_task():
    ids = {t.id for t in rows_for(seed.LIOR, seed.project())}
    assert "t-2" in ids


def test_member_does_not_see_others_confidential_tasks():
    ids = {t.id for t in rows_for(seed.DANA, seed.project())}
    assert ids == {"t-1", "t-3"}
