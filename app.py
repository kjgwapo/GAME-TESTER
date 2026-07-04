from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    notes = request.form["notes"]

    report = f"""
Title:
(Add a short title)

Description:
{notes}

Steps to Reproduce:
1.
2.
3.

Expected Result:


Actual Result:


Severity:
Medium
    
Priority:
Medium
"""

    return render_template("index.html", report=report)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)