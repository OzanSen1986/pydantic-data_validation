from pydantic import (
    BaseModel,
    ValidationError,
    ValidationInfo,
    Field,
    EmailStr,
    HttpUrl,
    SecretStr,
    field_validator,
    model_validator,
    computed_field,
    ConfigDict
)
from typing import Annotated, Literal
from datetime import datetime, UTC
from uuid import UUID, uuid4
import json


class User(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        strict = True,
        extra = "allow",
        validate_assignment=True,
        #frozen = False,
    )
    
    uid: UUID = Field(alias ="id", default_factory=uuid4)
    user_name: Annotated[str, Field(min_length=3, max_length=20)]
    email: EmailStr
    password: SecretStr
    website: HttpUrl | None = None
    age: Annotated[int, Field(ge=13, le=130)]
    verified_at: datetime | None = None
    bio: str = ""
    is_active: bool = True
    first_name: str = ""
    last_name: str = ""
    follower_count: int = 0


    @field_validator("user_name")
    @classmethod
    def validate_username(cls, v: str) -> str:
        if not v.replace("_", "").isalpha():
            raise ValueError("Username must be alphanumeric (underscores allowed)")
        return v.lower()
    
    @field_validator("website", mode="before")
    @classmethod
    def add_https(cls, v: str | None = None) -> str | None:
        if v and not v.startswith(("http://", "https://")):
            return f"https://{v}"
        return v
    
    @computed_field
    @property
    def display_name(self) -> str:
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.user_name

    @computed_field
    @property
    def is_influencer(self) -> bool:
        return self.follower_count >=10000


class Commment(BaseModel):
    content: str
    author_email: EmailStr
    likes: int = 0


class BlogPost(BaseModel):
    title: Annotated[str,Field(min_length=1, max_length=250)]
    content: Annotated[str, Field(min_length=10)]
    author: User
    view_count: int = 0
    is_published: bool = False
    tags: list[str] = Field(default_factory=list)
    create_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    status: Literal["draft", "published", "archived"] = "draft"
    slug:Annotated[str, Field(pattern=r"^[a-z0-9-]+$")]
    comments: list[Commment] = Field(default_factory=list)


class UserRegistration(BaseModel):
    email: EmailStr
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def passwords_match(self) -> "UserRegistration":
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self
    

# user_data = {
#     "id":"9ef85e65-1e36-34ab-9812-f3c478f7673e",
#     "user_name": "Ozan_Sen",
#     "email": "ozanokan@gmail.com",
#     "age": 39,
#     "password": "aleko1903BjK",
#     "notes": "Champions, Black Eagles ..."
# }

# user = User.model_validate_json(json.dumps(user_data))
# user.email = "ozaleko@gmail.com" # assignment to email field after data-validation.
# print(user.model_dump_json(indent=2))


# try:
#     registration = UserRegistration(
#         email = "ozanokan@gmail.com",
#         password="oz_wizard_5454",
#         confirm_password ="oz_wizard_5454"
#     )
#     print('Passwords confirmation completed...')
# except ValidationError as e:
#     print(e)

# post_data = {
#     "title": "Pydantic Models is super useful",
#     "content": "Pydantic makes you feel happy...",
#     "slug": "pydantic-models",
#     "author": {
#         "user_name": "ozansen",
#         "email": "ozanokan@gmail.com",
#         "age": 39,
#         "password": "aleko1903BjK",
#     },
#     "comments": [
#         {
#             "content": "Pydantic is good to learn!",
#             "author_email": "company@example.com",
#             "likes": 28,
#         },
#         {
#             "content": "Next topic to discuss: DataClasses?",
#             "author_email": "monitoring@example.com",
#             "likes": 55,
#         },
#     ],
# }

# post = BlogPost.model_validate(post_data)
# print(post.model_dump_json(indent=2, by_alias = True))


# user = User(
#     username = "ozansen",
#     email = "okanozan@gmail.com",
#     age = 39,
#     website = "ozsen",
#     password = "aleko1903BjK",
#     first_name = "Ozan",
#     last_name = "Sen"
# )

# print(user.model_validate_json(json.dumps(user)))





