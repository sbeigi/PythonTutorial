from fastapi import FastAPI

from .api import build_router
from .application import BookRoom
from .infrastructure import MemoryBookingRepository


def create_app() -> FastAPI:
    app = FastAPI()
    repository = MemoryBookingRepository()

    def provide_book_room() -> BookRoom:
        return BookRoom(repository)

    app.include_router(build_router(provide_book_room))
    return app


app = create_app()
