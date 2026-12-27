from fastapi.testclient import TestClient

from booking_demo.application import BookRoom
from booking_demo.domain import Booking, CapacityError
from booking_demo.main import create_app


class RecordingRepository:
    def __init__(self) -> None:
        self.rows: list[Booking] = []

    def add(self, booking: Booking) -> int:
        self.rows.append(booking)
        return 42


repository = RecordingRepository()
book_room = BookRoom(repository)
assert book_room.execute("A1", 2) == 42
try:
    book_room.execute("A1", 5)
except CapacityError:
    pass
else:
    raise AssertionError("Capacity rule was ignored")
assert repository.rows == [Booking("A1", 2)]
print("Application: 1 write; rejected booking was not saved")

with TestClient(create_app()) as client:
    for seats, expected in [(2, 201), (5, 409), (0, 422)]:
        response = client.post("/bookings", json={"room": "A1", "seats": seats})
        assert response.status_code == expected
        if seats == 2:
            assert response.json() == {"id": 1}
        print(f"HTTP: seats={seats} -> {response.status_code}")
