import datetime
from enum import Enum
import json

with open("data/Items.json") as r:
    items = json.loads(r.read())

ProductName = Enum("ProductName", {i["name"]: i["name"] for i in items["fish"]})
STOCK = {i["name"]: i for i in items["fish"]}


def check_stock(product: str, quantity: int, receive_date: datetime.date) -> str | None:
    if product not in STOCK.keys():
        return f"{product} not found in stock"

    # Item exists
    item = STOCK[product]
    # - check if expired
    expiry = datetime.date.fromisoformat(item["expiration date"])
    if expiry <= receive_date:
        return f"{product} found, but expired ({expiry}) before expected receive date ({receive_date})"

    # - check if enough quantity
    if item["quantity"] < quantity:
        return f"{product}: asked {quantity}, only {item['quantity']} in stock"

    # All check passed
    return None