from pydantic import BaseModel, Field


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2)
    email: str
    age: int = Field(ge=18)
    role: str


class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = Field(default=None, ge=18)
    role: str | None = None


class EmployeeResponse(BaseModel):
    id: str
    name: str
    email: str
    age: int
    role: str