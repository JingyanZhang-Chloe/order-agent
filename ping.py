import time
from google import genai

client = genai.Client()
for model in ["gemini-3.5-flash-lite", "gemini-3.6-flash"]:
    t = time.time()
    try:
        r = client.interactions.create(model=model, input="Say OK.")
        print(model, "->", r.output_text, f"({time.time() - t:.1f}s)")
    except Exception as e:
        print(model, "ERROR:", e)