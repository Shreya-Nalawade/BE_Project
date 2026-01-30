from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check")
def check():
    # Later: connect ML model here
    return "<h2>Risk Analysis Coming Soon</h2>"

if __name__ == "__main__":
    app.run(debug=True)
