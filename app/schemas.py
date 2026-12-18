from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

class CustomerInput(BaseModel):
    name: str = Field(min_length=1)
    city: str = Field(min_length=1)
    amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)

class CustomerOutput(CustomerInput):
    id: int
    model_config = ConfigDict(from_attributes=True)

class Question(BaseModel):
    text: str = Field(min_length=1)
