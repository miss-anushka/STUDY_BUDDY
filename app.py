from flask import Flask, render_template, request
import google.generativeai as genai

app = Flask(__name__)

# Replace with your Gemini API key
genai.configure(api_key="AQ.Ab8RN6LbWrvA0Ab1vNp3CkCB23fms61kF1WYwbN1kDqpE_XMAg")

model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    text = request.form["notes"]
    action = request.form["action"]

    if action == "summary":
        prompt = f"""
        Summarize the following notes in simple bullet points:

        {text}
        """

    elif action == "quiz":
        prompt = f"""
        Generate 5 multiple-choice questions with answers from:

        {text}
        """

    elif action == "flashcards":
        prompt = f"""
        Generate flashcards from these notes.

        Format:
        Q: Question
        A: Answer

        Notes:
        {text}
        """

    elif action == "explain":
        prompt = f"""
        Explain the following topic in very simple terms for a student:

        {text}
        """

    response = model.generate_content(prompt)

    return render_template(
        "index.html",
        result=response.text,
        notes=text
    )

if __name__ == "__main__":
    app.run(debug=True)