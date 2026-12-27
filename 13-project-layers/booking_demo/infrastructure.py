from .domain import Booking


class MemoryBookingRepository:
    def __init__(self) -> None:
        self.rows: dict[int, Booking] = {}

    def add(self, booking: Booking) -> int:
        booking_id = len(self.rows) + 1
        self.rows[booking_id] = booking
        return booking_id
