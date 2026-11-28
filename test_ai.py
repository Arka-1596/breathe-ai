import tomllib
from pathlib import Path
from google import genai

try:
    path = Path(".streamlit/secrets.toml")

    with path.open("rb") as file:
        secrets = tomllib.load(file)

    api_key = secrets["GEMINI_API_KEY"]
    model = secrets["GEMINI_MODEL"]

    client = genai.Client(api_key=api_key)

    print("=" * 50)
    print("BREATHE - CONNECTION TEST")
    print("=" * 50)

    print(f"Model: {model}")
    print("Sending request to Google Gemini...")

    response = client.models.generate_content(
        model=model,
        contents=(
            "Explain in three sentences how a family "
            "in Kolkata can reduce pollution exposure "
            "when the US AQI is 164."
        )
    )

    if not response.text:
        raise RuntimeError("Empty response from Gemini.")

    print("\nSTATUS: SUCCESS")
    print("\nAI RESPONSE:\n")
    print(response.text)

except Exception as error:
    print("\nSTATUS: FAILED")
    print(f"ERROR TYPE: {type(error).__name__}")
    print(f"ERROR: {error}")