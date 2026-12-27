from llm import extract
from decide import decide

message = input("Customer message: ")
extraction = extract(message)
result = decide(extraction)
print(result)






import datetime
from enum import Enum
import pydantic.types
import json
from google import genai
from pydantic import BaseModel, Field

client = genai.Client()
MODEL = "gemini-3.5-flash-lite"
DATE = datetime.date.today()
with open("data/Items.json") as r:
    items = json.loads(r.read())
ProductName = Enum("ProductName", {i["name"]: i["name"] for i in items["fish"]})

SYSTEM_PROMPT = (f"You are a helpful Stockline agent, your goal is to take a natural language order and convert it into our order format. This are all our current stocks:{items}"
                 f"current date: {DATE}"
                 f"If the item passes expiration date, act like it is out of stock and send a reminder and tell the customer it is currently unavailable"
                 f"If we don't have that item in our stock, tell the customer it is currently unavailable")


class Order(BaseModel):
    product_name: ProductName
    quantity: int | None = Field(None, gt=0, description="Only if the customer states a number")
    receive_date: datetime.date | None = Field(None, description="Only if the customer states a date")


class Orders(BaseModel):
    orders: list[Order] = Field(description="List of orders")


interaction = client.interactions.create(
    model=MODEL,
    system_instruction=SYSTEM_PROMPT,
    input=input(),
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Orders.model_json_schema()
    },
)

print(interaction.output_text)