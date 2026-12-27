from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator


class BookingInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    room: Annotated[str, Field(min_length=1)]
    seats: Annotated[int, Field(gt=0, strict=True)]
    priority: Literal["normal", "urgent"] = "normal"

    @field_validator("room", mode="before")
    @classmethod
    def clean_room(cls, value: object) -> object:
        return value.strip().upper() if isinstance(value, str) else value


def main() -> None:
    booking = BookingInput.model_validate({"room": " a1 ", "seats": 2})
    print(booking.model_dump())
    print(booking.model_dump_json())

    try:
        BookingInput.model_validate({"room": " ", "seats": "2", "debug": True})
    except ValidationError as error:
        for issue in error.errors():
            print(issue["loc"][0], issue["type"])


if __name__ == "__main__":
    main()
