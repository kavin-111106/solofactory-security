from app.approval import requires_human_approval, process_approval


def test_sensitive_action_requires_approval():
    assert requires_human_approval("email.send") is True


def test_normal_action_does_not_require_approval():
    assert requires_human_approval("customer.read") is False


def test_action_approved():
    result = process_approval("email.send", True)
    assert result["status"] == "approved"


def test_action_rejected():
    result = process_approval("email.send", False)
    assert result["status"] == "rejected"