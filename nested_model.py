from pydantic import BaseModel
from typing import List, Optional

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    username: str
    address: Optional[Address] = None

class Comment(BaseModel):
    id : int
    content: str
    replies: List[Comment]

Comment.re_build()    


comment = Comment(id=1, content="This is a comment", replies=[id = 2, content="This is a reply", replies=[]])
address = Address(street="123 Main St", city="Anytown", zip_code="12345")
user = User(username="john_doe", address=address)