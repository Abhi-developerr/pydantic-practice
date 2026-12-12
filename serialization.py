from pydantic import BaseModel, ConfigDict
from datetime import datetime

calss Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    username: str
    address: Optional[Address] = None
    created_at: datetime
    model_config = config

config = ConfigDict(json_encoders={datetime: lambda v: v.strftime('%Y-%m-%d %H:%M:%S')})


user = User(username="john_doe", address=Address(street="123 Main St", city="Anytown", zip_code="12345"), created_at=datetime.now())

print(user.model_dump_json())
print(user.model_dump())