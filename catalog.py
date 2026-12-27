from enum import Enum
import json

with open("data/Items.json") as r:
    items = json.loads(r.read())
ProductName = Enum("ProductName", {i["name"]: i["name"] for i in items["fish"]})
