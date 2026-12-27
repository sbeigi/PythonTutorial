from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI()


class BookingInput(BaseModel):
    room: Annotated[str, Field(min_length=1)]
    seats: Annotated[int, Field(gt=0)]


class BookingView(BaseModel):
    id: int
    room: str
    seats: int


bookings = {}


@app.post("/bookings", response_model=BookingView, status_code=status.HTTP_201_CREATED)
def create_booking(payload: BookingInput):
    booking_id = len(bookings) + 1
    row = {"id": booking_id, **payload.model_dump(), "internal_note": "demo"}
    bookings[booking_id] = row
    return row


@app.get("/bookings/{booking_id}", response_model=BookingView)
def get_booking(booking_id: int):
    row = bookings.get(booking_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    return row


@app.get("/bookings", response_model=list[BookingView])
def list_bookings(limit: Annotated[int, Query(ge=1, le=100)] = 10):
    return list(bookings.values())[:limit]
