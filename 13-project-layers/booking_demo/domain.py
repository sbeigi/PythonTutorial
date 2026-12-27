from dataclasses import dataclass


class CapacityError(ValueError):
    pass


@dataclass(frozen=True)
class Booking:
    room: str
    seats: int

    def __post_init__(self) -> None:
        if not 1 <= self.seats <= 4:
            raise CapacityError("A booking must have 1 to 4 seats")
