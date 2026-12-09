from taskboard import digest, seed


def test_digest_has_header_and_rows():
    csv_text = digest.digest_csv(seed.project())
    lines = csv_text.strip().splitlines()
    assert lines[0] == "task_id,title,assignee_id"
    assert len(lines) == 5


def test_admin_receives_digest():
    mails = digest.weekly_digest(seed.project(), seed.USERS)
    assert "t-4" in mails[seed.ADMIN.email]
