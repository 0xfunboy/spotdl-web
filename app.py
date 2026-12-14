"""Local preview of the spotdl-web sample library."""
from flask import Flask, render_template

app = Flask(__name__, template_folder="web/templates", static_folder=None)


@app.get("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1")
