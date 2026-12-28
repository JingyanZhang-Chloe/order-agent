from typing import Literal
from pydantic import BaseModel, Field
import datetime
from catalog import ProductName


class OrderLine(BaseModel):
    product_name: ProductName
    quantity: int | None = Field(None, gt=0, description="Only if the customer states a number")
    receive_date: datetime.date | None = Field(None, description="Only if the customer states a date")


class Extraction(BaseModel):
    lines: list[OrderLine] = Field(description="Items you could map to a catalog product")
    unclear: list[str] = Field(description="Parts of the message you could not map or understand")
    question_for_customer: str | None = Field(
        None, description="One short question if something is unclear or missing, else null")


class Decision(BaseModel):
    status: Literal["AUTO_ORDER", "ASK_CUSTOMER", "NEEDS_HUMAN"]
    to_customer: str | None = None
    to_worker: list[str] = []
    order: list[OrderLine] = []