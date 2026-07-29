from flask import Flask, render_template

from config import Config
from database import obtener_productos, verificar_conexion

app = Flask(__name__)
app.secret_key = Config.SECRET_KEY


@app.route("/")
def inicio():
    conexion_ok, mensaje_conexion = verificar_conexion()
    return render_template(
        "index.html", conexion_ok=conexion_ok, mensaje_conexion=mensaje_conexion
    )


@app.route("/productos", methods=["GET"])
def listar_productos():
    productos, error = obtener_productos()
    return render_template("productos.html", productos=productos, error=error)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def error_interno(error):
    return render_template("500.html"), 500


if __name__ == "__main__":
    app.run(debug=True)
