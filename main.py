import os
from flask import Flask, render_template, request, send_from_directory, url_for

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template("index.html")


@app.route('/temryuk')
def temryuk():
    return render_template("temryuk.html")

@app.route('/moscow')
def moscow():
    return render_template("moscow.html")

@app.route('/astrahan')
def astrahan():
    return render_template("astrahan.html")

@app.route('/irkutsk')
def irkutsk():
    return render_template("irkutsk.html")

@app.route('/p_k')
def p_k():
    return render_template("p_k.html")

@app.route('/rostov')
def rostov():
    return render_template("rostov.html")

@app.route('/uliyanovsk')
def uliyanovsk():
    return render_template("uliyanovsk.html")


if __name__ == '__main__':
    app.run(debug=True)
