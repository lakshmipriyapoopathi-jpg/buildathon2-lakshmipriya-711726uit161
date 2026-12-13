"""
Easy Math: Buildathon 2 project (Flask)

Run (terminal inside the project-flask folder):
    python app.py
Then open http://127.0.0.1:8000   (Ctrl+C to stop)
"""
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# History of calculations (a list instead of a database; resets on restart)
history = []


def to_number(text):
    """Turn text into an int or float, or return None if it isn't a number."""
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return None


@app.route("/")
def home():
    return render_template("index.html", history=history)


@app.route("/calculate", methods=["POST"])
def calculate():
    a = to_number(request.form.get("a", "").strip())
    b = to_number(request.form.get("b", "").strip())
    op = request.form.get("op", "add")

    if a is None:
        history.insert(0, "Error: first number is not valid")
        return redirect(url_for("home"))

    if op == "add":
        result = f"{a} + {b} = {a + b}"
    elif op == "subtract":
        result = f"{a} - {b} = {a - b}"
    elif op == "multiply":
        result = f"{a} × {b} = {a * b}"
    elif op == "divide":
        result = "Error: cannot divide by zero" if b == 0 else f"{a} ÷ {b} = {round(a / b, 6)}"
    elif op == "square":
        result = f"{a} × {a} = {a * a}"
    else:
        result = "Error: unknown operation"

    # Operations that need two numbers
    if op != "square" and b is None:
        result = "Error: second number is not valid"

    history.insert(0, result)      # newest first
    return redirect(url_for("home"))


@app.route("/clear", methods=["POST"])
def clear():
    history.clear()
    return redirect(url_for("home"))


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True, port=8000)
    