from database import Base
from sqlalchemy import Boolean, Column, Float, Integer, String


class Category(Base):
  __tablename__ = "category"
  category_id = Column(Integer, primary_key=True, index=True)
  category_code = Column(Integer)
  category_name = Column(String)
  description = Column(String)
  active = Column(String)


class Product(Base):
  __tablename__ = "product"
  product_id = Column(Integer,)
  product_code = Column(Integer)
  product_name = Column(String)
  unit_price = Column(Float)
  available_quantity = Column(Integer)
  active = Column(Boolean)
  category_id = Column(Integer)


class Loyality_customer(Base):
  __tablename__ = "loyality_customer"
  customer_id = Column(Integer, primary_key=True, index=True)
  mobile_number = Column(String)
  full_name = Column(String)
  email = Column(String)
  loyalty_points = Column(Float)
  registered_at = Column(Integer)


class Order(Base):
  __tablename__ = "order"
  order_id = Column(Integer, primary_key=True, index=True)
  customer_id = Column(Integer)
  order_date_time = Column(String)
  order_status = Column(String)
  total_amount = Column(Float)
  loyalty_points_earned = Column(Float)


class Order_Item(Base):
  __tablename__ = "order_item"
  order_item_id = Column(Integer, primary_key=True, index=True)
  order_id = Column(Integer)
  product_id = Column(Integer)
  quantity = Column(String)
  unit_price = Column(Float)
  subtotal = Column(Float)


class Category_Starter_Data(Base):
  __tablename__ = "category_starter_data"
  id = Column(Integer, primary_key=True)
  code = Column(String)
  name = Column(String)
  active = Column(Boolean)