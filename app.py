from flask import Flask, render_template, request, redirect
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app = Flask(__name__)

chat_history = []

PROMPTS = {

    "explain": """
Explain the concept in study-note format.

Rules:
- Use simple language
- Maximum 6 bullet points
- Include one real-world example
- Keep under 120 words
- Do NOT use markdown
- Do NOT use **, #, or code blocks
- Format neatly
""",

    "summarize": """
Summarize the text into concise study notes.

Rules:
- Use 5 bullet points maximum
- Keep only the most important information
- Do NOT use markdown
- Do NOT use **, #, or code blocks
- Keep under 100 words
""",

    "eli5": """
Explain this as if talking to a 5-year-old child.

Rules:
- Use very simple words
- Use a relatable everyday example
- Keep under 80 words
- Do NOT use markdown
- Do NOT use **, #, or code blocks
- Make it fun and easy to understand
"""
}


@app.route("/", methods=["GET", "POST"])
def home():

    response_text = ""

    if request.method == "POST":

        feature = request.form["feature"]
        user_text = request.form["user_text"]

        if not user_text.strip():
            response_text = "Please enter some text."

        else:

            prompt = PROMPTS[feature] + "\n" + user_text

            response = model.generate_content(prompt)

            response_text = response.text

            chat_history.append({
                "feature": feature,
                "user": user_text,
                "ai": response_text
            })

    return render_template(
        "index.html",
        response=response_text,
        history=chat_history
    )


@app.route("/clear")
def clear():
    chat_history.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)