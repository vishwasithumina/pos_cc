from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field, field_validator


class CategorySchema(BaseModel):
  category_id: int
  category_code: int
  category_name: str
  description: Optional[str] = None
  active: str

  class Config:
    from_attributes = True


class ProductCreate(BaseModel):
  product_code: int
  product_name: str
  unit_price: float = Field(..., gt=0)
  available_quantity: int
  active: bool
  category_id: int


class ProductResponse(BaseModel):
  product_id: int
  product_code: int
  product_name: str
  unit_price: float
  available_quantity: str
  active: bool
  category_id: int
  category: Optional[CategorySchema] = None

  class Config:
    from_attributes = True


class LoyaltyCustomerCreate(BaseModel):
  mobile_number: str
  full_name: str
  email: Optional[EmailStr] = None
  loyalty_points: float = 0.0


class LoyaltyCustomerResponse(BaseModel):
  customer_id: int
  mobile_number: str
  full_name: str
  email: Optional[str] = None
  loyalty_points: float
  registered_at: int

  class Config:
    from_attributes = True


class OrderItemCreate(BaseModel):
  product_id: int
  quantity: str
  unit_price: float
  subtotal: float


class OrderItemResponse(OrderItemCreate):
  order_item_id: int
  order_id: int

  class Config:
    from_attributes = True


class OrderCreate(BaseModel):
  customer_id: int
  order_status: str = "COMPLETED"
  total_amount: float = Field(..., gt=0)
  loyalty_points_earned: float
  items: List[OrderItemCreate]


class OrderResponse(BaseModel):
  order_id: int
  customer_id: int
  order_status: str
  total_amount: float
  loyalty_points_earned: float
  items: List[OrderItemResponse]

  class Config:
    from_attributes = True


class CategoryStarterDataSchema(BaseModel):
  id: int
  code: str
  name: str
  active: bool

  class Config:
    from_attributes = True