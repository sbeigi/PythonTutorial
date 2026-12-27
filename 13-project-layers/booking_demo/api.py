from collections.abc import Callable
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from .application import BookRoom
from .domain import CapacityError


class BookingInput(BaseModel):
    room: Annotated[str, Field(min_length=1)]
    seats: Annotated[int, Field(gt=0)]


class BookingView(BaseModel):
    id: int


def build_router(provide_book_room: Callable[[], BookRoom]) -> APIRouter:
    router = APIRouter(prefix="/bookings")

    @router.post("", status_code=201, response_model=BookingView)
    def create(payload: BookingInput, book_room: Annotated[BookRoom, Depends(provide_book_room)]):
        try:
            return BookingView(id=book_room.execute(payload.room, payload.seats))
        except CapacityError as error:
            raise HTTPException(status_code=409, detail=str(error)) from error

    return router
