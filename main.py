from database import Base, SessionLocal, engine
from fastapi import Depends, FastAPI
import models
from models import (
  Category,
  Category_Starter_Data,
  Loyality_customer,
  Order,
  Order_Item,
  Product,
)
from schemas import ProductCreate
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

category_Starter_Datas = [
    Category_Starter_Data(id=1, code="STATIONERY", name="Stationery", active=True),
    Category_Starter_Data(
        id=2, code="OFFICE", name="Office Supplies", active=True
    ),
    Category_Starter_Data(
        id=3, code="ELECTRONICS", name="Electronics", active=True
    ),
    Category_Starter_Data(
        id=4, code="ARCHIVED", name="Archived Range", active=True
    ),
]


def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()


def add_data_table():
  db = SessionLocal()

  existing_products = db.query(Product).first()
  existing_category_starter = db.query(Category_Starter_Data).first()

  if not existing_products and not existing_category_starter:
    db.add_all(category_Starter_Datas)
    db.commit()
    print("Initial data added successfully!")
  else:
    print("Data already exists. Skipping insertion.")
  db.close()


add_data_table()

app = FastAPI()


@app.post("/api/v1/products")
def add_item(product: ProductCreate, db: Session = Depends(get_db)):
  new_item = models.Product(**product.model_dump())
  db.add(new_item)
  db.commit()
  db.refresh(new_item)
  return new_item