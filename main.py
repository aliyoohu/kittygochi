from flask import Flask, render_template
from random import choice

cat_positions = ["bed", "shelf", "window"]

app = Flask(__name__)

@app.route('/')
def index():
    position = choice(cat_positions)
    return render_template('main.html', position=position)

if __name__ == "__main__":
    app.run(debug=True)