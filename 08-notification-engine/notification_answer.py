from collections.abc import Iterable
from typing import Protocol


class Sender(Protocol):
    def send(self, recipient: str, message: str) -> None: ...


class ConsoleSender:
    def send(self, recipient: str, message: str) -> None:
        print(f"{recipient}: {message}")


class RecordingSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        self.sent.append((recipient, message))


def notify(sender: Sender, recipients: Iterable[str], message: str) -> int:
    if not message.strip():
        raise ValueError("Message cannot be blank")

    count = 0
    for recipient in recipients:
        sender.send(recipient, message)
        count += 1
    return count


if __name__ == "__main__":
    recorder = RecordingSender()
    print(notify(recorder, ["Ava", "Ali"], "Ready"))
    print(recorder.sent)
