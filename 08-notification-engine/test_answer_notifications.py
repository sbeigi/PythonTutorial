import pytest

from notification_answer import RecordingSender, notify


def test_preserves_order_and_returns_count():
    sender = RecordingSender()
    recipients = iter(["Ava", "Ali", "Ava"])

    assert notify(sender, recipients, "Ready") == 3
    assert sender.sent == [("Ava", "Ready"), ("Ali", "Ready"), ("Ava", "Ready")]


def test_no_recipients_does_not_send():
    sender = RecordingSender()

    assert notify(sender, [], "Ready") == 0
    assert sender.sent == []


@pytest.mark.parametrize("message", ["", " \t "])
def test_blank_message_is_rejected_before_sending(message):
    sender = RecordingSender()

    with pytest.raises(ValueError, match="blank"):
        notify(sender, ["Ava", "Ali"], message)

    assert sender.sent == []
