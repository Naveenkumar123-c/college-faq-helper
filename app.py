from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None

    if request.method == "POST":
        question = request.form.get("question", "")
        # Temporary test response until you connect faq_reader.py / rules_bot.py
        result = {
            "answer": f"You asked: {question}",
            "source": "General Info",
            "mode": "faq"
        }

    return render_template("index.html", question=question, result=result)

@app.route("/about")
def about():
    return "<h1>College FAQ Helper</h1><p>built by Priyan.</p>"

@app.route("/mani")
def mani():
    return "<h1>Hi,Friend</h1><p>Manikavasagam.</p>"

@app.route("/pari")
def pari():
    return "<h1>Parthiban</h1><p>chikom_Parukuty.</p>"

if __name__ == "__main__":
    app.run(debug=True)