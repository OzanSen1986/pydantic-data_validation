from pydantic import BaseModel, ValidationError, Field, EmailStr, HttpUrl, SecretStr, field_validator, model_validator, ValidationInfo, computed_field, ConfigDict
from datetime import datetime, UTC
from typing import Annotated, Literal
from uuid import UUID, uuid4
import json


class User(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        frozen = False,
        strict=False
    )

    uid: UUID = Field(default_factory = uuid4)
    name: Annotated[str, Field(str, min_length=10, max_length=50)]
    age: Annotated[int, Field(ge=13, le=90)]
    email: EmailStr
    tags: list[str] = Field(default_factory=list)
    is_active: bool | None = None
    post_date: datetime | None = Field(default_factory= lambda: datetime.now(UTC))


def main():
    try:
        post_data = {"name": "Ivan Simulyanov", "age": 35, "tags": ["posted", "normalized"], "is_active": False, "email": "ivan_cardo@yahoo.com"}
        user = User.model_validate(post_data)
        print(user)
    except ValidationError as e:
        print(e)

if __name__ == "__main__":
    main()




