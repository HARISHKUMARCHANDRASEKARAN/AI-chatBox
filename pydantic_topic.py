from pydantic import BaseModel


class Person(BaseModel):
    name: str
    age: int
    email: str


valid_data = Person(
    name="harish",
    age=23,
    email="harish@gmail.com"
)

print(valid_data)

