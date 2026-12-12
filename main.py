from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

student = Student(name="Abhishek", age=21)

print(student)