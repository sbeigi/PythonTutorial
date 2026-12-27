from typing import Protocol

from .domain import Booking


class BookingRepository(Protocol):
    def add(self, booking: Booking) -> int: ...


class BookRoom:
    def __init__(self, repository: BookingRepository) -> None:
        self.repository = repository

    def execute(self, room: str, seats: int) -> int:
        return self.repository.add(Booking(room, seats))
