
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("ANTHROPIC_AUTH_TOKEN"),
    base_url=os.getenv("ANTHROPIC_BASE_URL")
)

try:
    response = client.chat.completions.create(
        model=os.getenv("ANTHROPIC_MODEL"),
        messages=[
            {
                "role": "user",
                "content": "Salom! O'zbek tilida javob ber."
            }
        ],
        max_tokens=150
    )

    print("Javob obyekti:")
    print(response)

    if response.choices:
        print("\nMatn:")
        print(response.choices[0].message.content)
    else:
        print("Model bo'sh javob qaytardi.")

except Exception as e:
    print("Xato:", type(e).__name__)
    print(str(e))
