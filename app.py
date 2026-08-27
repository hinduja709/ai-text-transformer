from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/transform", methods=["POST"])
def transform():
    try:
        data = request.get_json()

        text = data.get("text", "")
        action = data.get("action", "")

        prompts = {
            "summarize": "Summarize the following text clearly and concisely:\n\n",
            "simplify": "Rewrite the following text in simple, easy-to-understand language:\n\n",
            "professional": "Rewrite the following text in a professional tone:\n\n",
            "grammar": "Correct the grammar and spelling. Return only the corrected text:\n\n",
            "keypoints": "Extract the important key points from the following text:\n\n"
        }

        prompt = prompts.get(action, "") + text

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return jsonify({
            "result": response.text
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({
            "result": f"Error: {str(e)}"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)