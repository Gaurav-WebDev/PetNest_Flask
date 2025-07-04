from flask import Flask , render_template

app = Flask(__name__)

@app.route("/")
def showHome():
    return render_template('index.html' ,  name = "Gaurav")

@app.route("/about")
def showAbout():
    return render_template('about.html')


if __name__ == "__main__":
    app.run(debug=True)