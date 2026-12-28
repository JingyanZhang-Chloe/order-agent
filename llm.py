from google import genai
import datetime
from models import Extraction

client = genai.Client()
MODEL = "gemini-3.5-flash-lite"
DATE = datetime.date.today()


def extract(history: list[str]) -> Extraction:
    SYSTEM_PROMPT = (
        "You read customer orders for a fish wholesaler.\n"
        f"Today is {DATE.strftime('%A %Y-%m-%d')}.\n"
        "Extract only what the customer clearly says. Never invent a quantity or a date.\n"
        "Anything you cannot map to a catalog product goes in 'unclear'.\n"
        "If something is unclear or missing, write one short question in the customer's language.\n"
        "You get the whole conversation. Extract the order from all customer messages together.\n"
    )

    conversation = "\n".join(history)

    interaction = client.interactions.create(
        model=MODEL,
        system_instruction=SYSTEM_PROMPT,
        input=conversation,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Extraction.model_json_schema()
        },
    )

    return Extraction.model_validate_json(interaction.output_text)