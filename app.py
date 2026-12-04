from flask import Flask

app = Flask(__name__)


def sumar(a, b):
    return a + b


@app.route("/")
def inicio():
    return "<h1>Bienvenido a mi aplicación web</h1>"


@app.route("/sumar/<int:a>/<int:b>")
def calcular_suma(a, b):
    return {"resultado": sumar(a, b)}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)