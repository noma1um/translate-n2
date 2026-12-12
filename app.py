from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

app = Flask(__name__)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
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
        task = """
        Inglizcha matnni grammatik jihatdan tekshir.
        Xatolarni o‘zbek tilida tushuntir.
        To‘g‘ri variantini ber.
        """
    else:
        task = """
        Inglizcha matnni o‘zbek tiliga tarjima qil.
        Grammatik xatolarini ham aniqlab, to‘g‘ri variantini ko‘rsat.
        Tabiiy va tushunarli o‘zbek tilidan foydalan.
        """

    prompt = f"""
    {task}

    Javobni faqat quyidagi JSON formatida ber:

    {{
        "translation": "O‘zbekcha tarjima",
        "corrected": "Inglizcha to‘g‘ri variant",
        "explanation": "Xatolar va ularning o‘zbekcha tushuntirishi"
    }}

    Inglizcha matn:
    {text}
    """

    try:
        response = client.responses.create(
            model="gpt-5",
            input=prompt
        )

        result = json.loads(response.output_text)

        return jsonify(result)

    except Exception as error:
        app.logger.exception("AI API xatosi")
        return jsonify({
            "error": "AI bilan aloqa vaqtincha ishlamadi."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

    from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

client = OpenAI(
    api_key=os.getenv("OPENAI_AUTH_TOKEN"),
    base_url="https://codecraftapi.com/v1"
)


# response = client.responses.create(
#     model="gpt-4.1-mini",
#     input="Salom! Sen kimsan?"
# )

# print(response.output_text)