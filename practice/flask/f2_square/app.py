import math
from flask import Flask, request

app = Flask(__name__)


def parse_number(text):
    """Turn text into an int or float, or return None if it isn't a number."""
    text = text.strip()
    try:
        return int(text)          # keeps big whole numbers exact
    except ValueError:
        pass
    try:
        x = float(text)
    except ValueError:
        return None
    return x if math.isfinite(x) else None


@app.route("/")
def home():
    return """
        <h1>Square a number</h1>
        <form action="/square" method="get">
            <input type="number" name="n" step="any" placeholder="Enter any number" required>
            <button type="submit">Square it</button>
        </form>
    """


@app.route("/square")
@app.route("/square/<text>")
def square(text=None):
    # Value comes from the form (?n=...) or from the URL (/square/7)
    if text is None:
        text = request.args.get("n", "")

    n = parse_number(text)
    if n is None:
        return f"<h1>'{text}' is not a number</h1><a href='/'>Try again</a>"

    result = n * n
    if isinstance(result, float):
        result = round(result, 10)   # hides float noise like 0.010000000000000002

    return f"<h1>{n} × {n} = {result}</h1><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)git add .