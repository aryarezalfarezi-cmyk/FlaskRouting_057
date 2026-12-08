
from flask import Flask, render_template
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static")
)

@app.route("/")
def index():
    return render_template("login.html")


if __name__ == "__main__":
    print("Template ditemukan:",
          (BASE_DIR / "templates" / "login.html").exists())

    app.run(debug=True)
