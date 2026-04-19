from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/lower", methods=["GET", "POST"])
def lower():
    if request.method == "POST":
        text = request.form["text"]

        result = text.lower()

        return render_template("result35.html", result=result)

    return render_template("index35.html")

if __name__ == "__main__":
    app.run(debug=True)
