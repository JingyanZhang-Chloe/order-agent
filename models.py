from pydantic import BaseModel, Field
import datetime
from catalog import ProductName


class Order(BaseModel):
    product_name: ProductName
    quantity: int | None = Field(None, gt=0, description="Only if the customer states a number")
    receive_date: datetime.date | None = Field(None, description="Only if the customer states a date")


class Orders(BaseModel):
    orders: list[Order] = Field(description="List of orders")
