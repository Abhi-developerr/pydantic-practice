from pydantic import BaseModel, Field
from typing import List, Optional, Dict



class Student(BaseModel):

    name : str = Field(..., description="The name of the student")
    age : int = Field(..., description="The age of the student")
    subjects : List[str] = Field(..., description="The subjects the student is studying")
    address : Optional[Dict[str, str]] = Field(None, description="The address of the student")