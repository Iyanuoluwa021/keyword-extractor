from flask import Flask, render_template, request
from keyword_extractor import extract_keywords
from collections import Counter
import re

app = Flask(__name__)


def get_word_frequency(text):
    words = re.findall(r'\b\w+\b', text.lower())
    counts = Counter(words)
    common = counts.most_common(10)

    labels = [w[0] for w in common]
    values = [w[1] for w in common]

    return labels, values


@app.route("/", methods=["GET", "POST"])
def index():

    keywords = []
    text = ""
    labels = []
    values = []

    if request.method == "POST":
        text = request.form["text"]

        keywords = extract_keywords(text, top_n=10)

        labels, values = get_word_frequency(text)

    return render_template(
        "index.html",
        keywords=keywords,
        text=text,
        labels=labels,
        values=values
    )


if __name__ == "__main__":
    app.run(debug=True)