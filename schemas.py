from typing import Optional
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str
    role: Optional[str] = 'customer'


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'


class OrderCreate(BaseModel):
    restaurant_id: int
    total_amount: float
    items: list[dict] | None = None
    customer_name: str | None = None
