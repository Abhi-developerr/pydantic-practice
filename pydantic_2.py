from pydantic import BaseModel
from typing import List, Optional, Dict

class Student(BaseModel):
    name: str
    age: int
    subjects: List[str]
    address: Optional[Dict[str, str]] = None


    