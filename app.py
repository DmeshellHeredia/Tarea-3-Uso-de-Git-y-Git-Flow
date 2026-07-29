from decimal import Decimal, InvalidOperation

from flask import Flask, flash, redirect, render_template, request, url_for

from config import Config
from database import crear_producto, obtener_productos, verificar_conexion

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


@app.route("/productos/nuevo", methods=["GET", "POST"])
def registrar_producto():
    valores = {"nombre": "", "precio": "", "cantidad": "", "categoria": ""}

    if request.method == "POST":
        valores["nombre"] = request.form.get("nombre", "").strip()
        valores["precio"] = request.form.get("precio", "").strip()
        valores["cantidad"] = request.form.get("cantidad", "").strip()
        valores["categoria"] = request.form.get("categoria", "").strip()

        mensaje_error = "No fue posible registrar el producto. Revisa los datos ingresados."

        if not all(valores.values()):
            flash(mensaje_error, "error")
            return render_template("productos_nuevo.html", valores=valores)

        try:
            precio = Decimal(valores["precio"])
            cantidad = int(valores["cantidad"])
        except (InvalidOperation, ValueError):
            flash(mensaje_error, "error")
            return render_template("productos_nuevo.html", valores=valores)

        exito, error_creacion = crear_producto(
            valores["nombre"], precio, cantidad, valores["categoria"]
        )
        if exito:
            flash("Producto registrado correctamente.", "exito")
            return redirect(url_for("listar_productos"))

        flash(error_creacion, "error")

    return render_template("productos_nuevo.html", valores=valores)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def error_interno(error):
    return render_template("500.html"), 500


if __name__ == "__main__":
    app.run(debug=True)
