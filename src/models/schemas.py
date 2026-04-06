from pydantic import BaseModel, Field
from typing import Optional


class LoginRequest(BaseModel):
    username: str
    password: str
    expires_in_mins: int = Field(default=30, alias="expiresInMins")


class LoginResponse(BaseModel):
    id: int
    username: str
    email: str
    first_name: str = Field(alias="firstName")
    last_name: str = Field(alias="lastName")
    access_token: str = Field(alias="accessToken")
    refresh_token: str = Field(alias="refreshToken")

    model_config = {"populate_by_name": True}


class Product(BaseModel):
    id: int
    title: str
    description: str
    price: float
    discount_percentage: float = Field(alias="discountPercentage")
    rating: float
    stock: int
    brand: Optional[str] = None
    category: str
    thumbnail: str

    model_config = {"populate_by_name": True}


class ProductsResponse(BaseModel):
    products: list[Product]
    total: int
    skip: int
    limit: int