from google import genai
import datetime
from models import Extraction


def extract(message: str) -> Extraction:
    client = genai.Client()
    MODEL = "gemini-3.5-flash-lite"
    DATE = datetime.date.today()

    SYSTEM_PROMPT = (
        f"You are a helpful Stockline agent, your goal is to take a natural language order and convert it into our order format. This are all our current stocks:{items}"
        f"current date: {DATE}"
        f"If the item passes expiration date, act like it is out of stock and send a reminder and tell the customer it is currently unavailable"
        f"If we don't have that item in our stock, tell the customer it is currently unavailable")

    interaction = client.interactions.create(
        model=MODEL,
        system_instruction=SYSTEM_PROMPT,
        input=message,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Extraction.model_json_schema()
        },
    )

    print(interaction.output_text)
    return Extraction.model_validate_json(interaction.output_text)