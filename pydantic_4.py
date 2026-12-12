from pydantic import BaseModel, field_validator, model_validater

class Student(BaseModel):
    name: str
    age: int
    subjects: list[str]
    address: dict[str, str] | None = None

    @field_validator("name")
    def validate_name(cls, value):
        if not value:
            raise ValueError("Name cannot be empty")
        return value

    @field_validator("age")
    def validate_age(cls, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        return value

    @model_validater
    def validate_subjects(cls, values):
        subjects = values.get("subjects", [])
        if not subjects:
            raise ValueError("Subjects list cannot be empty")
        return values