
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

app = Flask(__name__)

client = OpenAI(
    api_key=os.getenv("ANTHROPIC_AUTH_TOKEN"),
    base_url="https://codecraftapi.com/v1"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/translate", methods=["POST"])
def translate():
    data = request.get_json(silent=True) or {}

    text = data.get("text", "").strip()
    mode = data.get("mode", "translate")

    if not text:
        return jsonify({"error": "Matn kiritilmagan"}), 400

    if len(text) > 1000:
        return jsonify({"error": "Matn juda uzun"}), 400

    if mode == "check":
        task = (
            "Inglizcha matn grammatikasini tekshir. "
            "Xatolarni o'zbekcha tushuntir va to'g'ri variantini ber."
        )
    else:
        task = (
            "Inglizcha matnni o'zbek tiliga tarjima qil. "
            "Grammatik xatolarini aniqlab, to'g'ri variantini ko'rsat."
        )

    prompt = f"""
{task}

Quyidagi JSON formatida javob ber:
{{
  "translation": "O'zbekcha tarjima",
  "corrected": "Inglizcha to'g'ri variant",
  "explanation": "O'zbekcha tushuntirish"
}}

Inglizcha matn: {text}
"""

    try:
        response = client.chat.completions.create(
            model="claude-sonnet-5",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=1000
        )

        answer = response.choices[0].message.content

        if not answer:
            return jsonify({
                "error": "AI matnli javob qaytarmadi. Boshqa modelni sinab ko'ring."
            }), 502

        result = json.loads(answer)
        return jsonify(result)

    except Exception:
        app.logger.exception("AI API xatosi")
        return jsonify({
            "error": "AI bilan aloqa yoki javobni o'qishda xato yuz berdi."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
